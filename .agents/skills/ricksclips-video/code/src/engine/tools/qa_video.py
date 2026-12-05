import argparse
import re
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

from media_common import (
    InputError,
    ensure_new_directory,
    known_keys,
    load_json,
    local_file,
    loudness,
    number,
    probe,
    publish_directory,
    run,
    write_json,
)

KINDS = {"black", "white", "freeze", "scene_change"}


def validate_plan(value):
    known_keys(value, {"planned", "expected", "target_lufs"}, "QA plan")
    expected = value.get("expected", {})
    limits = {
        "width": (1, 16384),
        "height": (1, 16384),
        "fps": (1, 120),
        "duration": (0.001, 600),
        "sample_rate": (8000, 192000),
        "channels": (1, 8),
    }
    known_keys(expected, limits, "expected specs")
    for key, setting in expected.items():
        number(setting, key, *limits[key])
    planned = value.get("planned", [])
    if not isinstance(planned, list) or len(planned) > 256:
        raise ValueError("planned must be a list of at most 256 ranges")
    for item in planned:
        known_keys(
            item, {"start_frame", "end_frame", "kinds", "reason"}, "planned range"
        )
        for key in ("start_frame", "end_frame"):
            number(item.get(key), key, 0, 72000)
            if not isinstance(item[key], int):
                raise InputError("Planned frame boundaries must be integers")
        if item["end_frame"] <= item["start_frame"]:
            raise ValueError(
                "Planned ranges must have end_frame greater than start_frame"
            )
        kinds = item.get("kinds")
        if not isinstance(kinds, list) or not kinds:
            raise ValueError("Planned ranges must name valid finding kinds")
        if any(not isinstance(kind, str) or kind not in KINDS for kind in kinds):
            raise ValueError("Planned ranges must name valid finding kinds")
        if not isinstance(item.get("reason"), str) or not item["reason"].strip():
            raise ValueError("Every planned range needs a written reason")
    return {
        "expected": expected,
        "planned": planned,
        "target_lufs": number(
            value.get("target_lufs", -14), "target loudness", -24, -9
        ),
    }


def parse_frame_metadata(lines):
    keys = {
        "lavfi.signalstats.YAVG": "luma",
        "lavfi.signalstats.YDIF": "difference",
        "lavfi.scd.score": "scene_score",
    }
    current = None

    def checked(frame):
        if not all(key in frame for key in keys.values()):
            raise ValueError("FFmpeg returned incomplete frame statistics")
        return frame

    for line in lines:
        match = re.match(r"frame:(\d+)\s", line)
        if match:
            if current is not None:
                yield checked(current)
            current = {"frame": int(match.group(1))}
        elif current is not None and "=" in line:
            key, value = line.strip().split("=", 1)
            if key in keys:
                current[keys[key]] = number(float(value), key, 0, 255)
    if current is not None:
        yield checked(current)


def analyze_frames(frames, planned, freeze_frames=12):
    findings = []
    waived = []
    active: dict[str, int] = {}
    count = 0
    total_luma = 0

    def record(kind, start, end):
        finding = {"kind": kind, "start_frame": start, "end_frame": end}
        waiver = next(
            (
                item
                for item in planned
                if kind in item["kinds"]
                and item["start_frame"] <= start
                and end <= item["end_frame"]
            ),
            None,
        )
        if waiver:
            waived.append({**finding, "reason": waiver["reason"]})
        else:
            findings.append(finding)

    def flagged(kind, index):
        return not any(
            kind in item["kinds"] and item["start_frame"] <= index < item["end_frame"]
            for item in planned
        )

    for frame in frames:
        index = frame["frame"]
        if index != count:
            raise ValueError("Decoded frame indices are not contiguous")
        count += 1
        total_luma += frame["luma"]
        signals = {
            "black": frame["luma"] < 20,
            "white": frame["luma"] > 232,
            "scene_change": index > 0 and frame["scene_score"] >= 10,
        }
        for kind, present in signals.items():
            if present and flagged(kind, index):
                active.setdefault(kind, index)
            else:
                if kind in active:
                    record(kind, active.pop(kind), index)
                if present:
                    record(kind, index, index + 1)
        if index > 0 and frame["difference"] < 0.05:
            active.setdefault("freeze", index - 1)
        elif "freeze" in active:
            start = active.pop("freeze")
            if index - start >= freeze_frames:
                record("freeze", start, index)
    for kind, start in active.items():
        if kind != "freeze" or count - start >= freeze_frames:
            record(kind, start, count)
    if not count:
        raise ValueError("No video frames were decoded")
    return {
        "count": count,
        "mean_luma": total_luma / count,
        "findings": findings,
        "waived": waived,
    }


def inspect_video(path):
    metadata = probe(path)
    videos = [
        stream
        for stream in metadata["streams"]
        if stream["codec_type"] == "video"
        and not stream.get("disposition", {}).get("attached_pic")
    ]
    if not videos:
        raise ValueError("Media contains no video stream")
    video = videos[0]
    fps = float(Fraction(video["avg_frame_rate"]))
    number(fps, "video fps", 1, 120)
    duration = float(video.get("duration", metadata["format"].get("duration", 0)))
    number(duration, "video duration", 0.001, 600)
    audios = [
        stream for stream in metadata["streams"] if stream["codec_type"] == "audio"
    ]
    audio = audios[0] if audios else None
    specs = {
        "width": video["width"],
        "height": video["height"],
        "fps": fps,
        "duration": duration,
    }
    if audio:
        specs.update(sample_rate=int(audio["sample_rate"]), channels=audio["channels"])
    return specs, audio, video["index"]


def check_audio(path, audio, specs, target, allow_silent):
    if audio is None:
        return None, [] if allow_silent else ["missing_audio"]
    measured = loudness(path, target)
    errors = []
    if measured["integrated_lufs"] is None:
        if not allow_silent:
            errors.append("silent_audio")
    else:
        if abs(measured["integrated_lufs"] - target) > 1:
            errors.append("loudness_out_of_range")
        if measured["true_peak_db"] is None or measured["true_peak_db"] > -1:
            errors.append("true_peak_out_of_range")
    if "duration" in audio and abs(float(audio["duration"]) - specs["duration"]) > max(
        0.05, 2 / specs["fps"]
    ):
        errors.append("audio_duration_mismatch")
    return {key: measured[key] for key in ("integrated_lufs", "true_peak_db")}, errors


def report_markdown(report):
    lines = [
        f"# Rendered Video QA: {'PASS' if report['passed'] else 'REVIEW REQUIRED'}",
        "",
        f"Specs: {report['specs']}",
        f"Audio: {report['audio']}",
        "",
        "## Export Errors",
    ]
    lines += [f"- {error}" for error in report["errors"]] or ["- None"]
    lines += ["", "## Frame Findings"]
    lines += [
        f"- {item['kind']}: frames {item['start_frame']} through {item['end_frame'] - 1}"
        for item in report["frames"]["findings"]
    ] or ["- None"]
    lines += [
        "",
        f"Explicitly waived findings: {len(report['frames']['waived'])}. See report.json.",
        "",
        "Automated checks do not replace full-picture visual review and listening.",
    ]
    return "\n".join(lines) + "\n"


def check_video(path, output, plan, allow_silent=False):
    ensure_new_directory(output)
    path = local_file(str(path), Path.cwd())
    specs, audio, stream_index = inspect_video(path)
    result = run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-nostdin",
            "-protocol_whitelist",
            "file,pipe",
            "-i",
            str(path),
            "-map",
            f"0:{stream_index}",
            "-vf",
            (
                "scale=180:320:force_original_aspect_ratio=decrease:out_range=tv,"
                "format=yuv444p,signalstats,scdet=threshold=10,metadata=mode=print:file=-"
            ),
            "-an",
            "-fps_mode",
            "passthrough",
            "-f",
            "null",
            "-",
        ]
    )
    frames = analyze_frames(
        parse_frame_metadata(result.stdout.splitlines()),
        plan["planned"],
        freeze_frames=max(2, round(0.4 * specs["fps"])),
    )
    measured, errors = check_audio(
        path, audio, specs, plan["target_lufs"], allow_silent
    )
    for key, expected in plan["expected"].items():
        tolerance = 1 / specs["fps"] if key == "duration" else 0.001
        if key not in specs or abs(specs[key] - expected) > tolerance:
            errors.append(f"{key}_mismatch")
    if abs(frames["count"] - specs["duration"] * specs["fps"]) > 1.5:
        errors.append("frame_count_mismatch")
    if any(item["end_frame"] > frames["count"] for item in plan["planned"]):
        errors.append("planned_range_outside_video")
    report = {
        "passed": not errors and not frames["findings"],
        "specs": specs,
        "audio": measured,
        "errors": errors,
        "frames": frames,
        "planned": plan["planned"],
    }
    with tempfile.TemporaryDirectory(prefix="shorts-qa-") as temporary:
        directory = Path(temporary)
        write_json(directory / "report.json", report)
        (directory / "report.md").write_text(report_markdown(report), encoding="utf-8")
        publish_directory(directory, output)
    return report["passed"]


def main():
    parser = argparse.ArgumentParser(
        description="Check local rendered video frames, audio and export specs."
    )
    parser.add_argument("video", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--plan", type=Path)
    parser.add_argument(
        "--allow-silent",
        action="store_true",
        help="Allow absent/silent audio in previews only.",
    )
    args = parser.parse_args()
    try:
        plan = validate_plan(load_json(args.plan) if args.plan else {})
        passed = check_video(
            args.video, args.output.absolute(), plan, args.allow_silent
        )
    except (OSError, ValueError, ZeroDivisionError, subprocess.TimeoutExpired) as error:
        print(f"Video QA failed: {error}", file=sys.stderr)
        return 2
    print(f"{'PASS' if passed else 'REVIEW REQUIRED'}: {args.output / 'report.md'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
