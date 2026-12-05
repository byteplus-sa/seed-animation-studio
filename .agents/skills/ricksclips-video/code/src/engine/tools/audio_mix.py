import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from media_common import (
    SAMPLE_RATE,
    InputError,
    audio_stream,
    ensure_new_directory,
    known_keys,
    load_json,
    local_file,
    loudness,
    number,
    publish_directory,
    run,
    write_json,
)


def validate_manifest(value, base):
    known_keys(
        value,
        {
            "duration",
            "voice",
            "music",
            "music_gain_db",
            "voice_gain_db",
            "loop_music",
            "target_lufs",
            "cues",
        },
        "mix",
    )
    duration = number(value.get("duration"), "duration", 1 / SAMPLE_RATE, 600)
    cues = value.get("cues", [])
    if not isinstance(cues, list) or len(cues) > 256:
        raise ValueError("cues must be a list of at most 256 items")
    validated = []
    for cue in cues:
        known_keys(cue, {"file", "at", "gain_db"}, "cue")
        at = number(cue.get("at"), "cue time", 0, duration)
        if at >= duration:
            raise ValueError("Cue time must precede the picture end")
        validated.append(
            {
                "file": local_file(cue.get("file"), base),
                "at": at,
                "gain_db": number(cue.get("gain_db", -6), "cue gain", -60, 12),
            }
        )
    loop_music = value.get("loop_music", True)
    if not isinstance(loop_music, bool):
        raise InputError("loop_music must be true or false")
    return {
        "duration": duration,
        "voice": local_file(value.get("voice"), base),
        "music": local_file(value["music"], base)
        if value.get("music") is not None
        else None,
        "music_gain_db": number(value.get("music_gain_db", -12), "music gain", -60, 12),
        "voice_gain_db": number(value.get("voice_gain_db", 0), "voice gain", -60, 12),
        "target_lufs": number(
            value.get("target_lufs", -14), "target loudness", -24, -9
        ),
        "loop_music": loop_music,
        "cues": validated,
    }


def audio_input(path, loop=False):
    return (["-stream_loop", "-1"] if loop else []) + [
        "-protocol_whitelist",
        "file,pipe",
        "-i",
        str(path),
    ]


def prepare_audio(index, gain):
    return (
        f"[{index}:a:0]aresample={SAMPLE_RATE},"
        f"aformat=sample_fmts=fltp:channel_layouts=stereo,"
        f"asetpts=PTS-STARTPTS,volume={gain}dB"
    )


def wav_output(label, path, codec="pcm_s24le"):
    return [
        "-map",
        label,
        "-c:a",
        codec,
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        "2",
        str(path),
    ]


def make_stems(config, destination):
    samples = round(config["duration"] * SAMPLE_RATE)
    length = f"apad,atrim=end_sample={samples}"
    command = ["ffmpeg", "-v", "error", "-nostdin", "-n"]
    command += audio_input(config["voice"])
    filters = [
        prepare_audio(0, config["voice_gain_db"]) + f",{length},asplit=2[voice][key]"
    ]
    index = 1
    if config["music"]:
        command += audio_input(config["music"], config["loop_music"])
        filters.append(
            prepare_audio(index, config["music_gain_db"]) + f",{length}[bed]"
        )
        index += 1
    else:
        filters.append(
            f"anullsrc=r={SAMPLE_RATE}:cl=stereo,atrim=end_sample={samples}[bed]"
        )
    filters.append(
        "[bed][key]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=250:makeup=1,"
        f"{length}[music]"
    )
    cue_labels = []
    for cue_index, cue in enumerate(config["cues"]):
        command += audio_input(cue["file"])
        delay = round(cue["at"] * SAMPLE_RATE)
        label = f"cue{cue_index}"
        filters.append(
            prepare_audio(index, cue["gain_db"])
            + f",adelay={delay}S:all=1,{length}[{label}]"
        )
        cue_labels.append(f"[{label}]")
        index += 1
    if cue_labels:
        filters.append(
            "".join(cue_labels)
            + f"amix=inputs={len(cue_labels)}:normalize=0:duration=longest,{length}[sfx]"
        )
    else:
        filters.append(
            f"anullsrc=r={SAMPLE_RATE}:cl=stereo,atrim=end_sample={samples}[sfx]"
        )
    command += ["-filter_complex", ";".join(filters)]
    for name in ("voice", "music", "sfx"):
        command += wav_output(f"[{name}]", destination / f"{name}.wav", "pcm_f32le")
    run(command)


def make_master(config, stems, scratch):
    raw = scratch / "raw.wav"
    command = ["ffmpeg", "-v", "error", "-nostdin", "-n"]
    for name in ("voice", "music", "sfx"):
        command += audio_input(stems / f"{name}.wav")
    command += [
        "-filter_complex",
        "[0:a][1:a][2:a]amix=inputs=3:normalize=0:duration=longest[raw]",
        "-map",
        "[raw]",
        "-c:a",
        "pcm_f32le",
        str(raw),
    ]
    run(command)
    target = config["target_lufs"]
    measured = loudness(raw, target)
    if measured["integrated_lufs"] is None:
        raise ValueError("Mix is silent or too short to measure loudness")
    analysis = measured["analysis"]
    for key in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset"):
        number(float(analysis[key]), key, -200, 200)
    normalize = (
        f"loudnorm=I={target}:TP=-1.5:LRA=11:"
        f"measured_I={analysis['input_i']}:measured_TP={analysis['input_tp']}:"
        f"measured_LRA={analysis['input_lra']}:measured_thresh={analysis['input_thresh']}:"
        f"offset={analysis['target_offset']}:linear=true"
    )
    samples = round(config["duration"] * SAMPLE_RATE)
    final = stems / "mix.wav"
    run(
        ["ffmpeg", "-v", "error", "-nostdin", "-n"]
        + audio_input(raw)
        + [
            "-af",
            f"{normalize},aresample={SAMPLE_RATE},apad,atrim=end_sample={samples}",
        ]
        + wav_output("0:a:0", final)
    )
    verified = loudness(final, target)
    if verified["integrated_lufs"] is None or verified["true_peak_db"] is None:
        raise ValueError("Final mix has no measurable audio")
    if abs(verified["integrated_lufs"] - target) > 1 or verified["true_peak_db"] > -1:
        raise ValueError("Final mix failed loudness or true-peak verification")
    return {key: verified[key] for key in ("integrated_lufs", "true_peak_db")}


def export_stems(stems, destination):
    for name in ("voice", "music", "sfx"):
        source = stems / f"{name}.wav"
        peak = loudness(source)["true_peak_db"]
        if peak is not None and peak > 0:
            raise ValueError(
                f"{name} stem would clip; reduce its gain or overlapping cues"
            )
        run(
            ["ffmpeg", "-v", "error", "-nostdin", "-n"]
            + audio_input(source)
            + wav_output("0:a:0", destination / source.name)
        )


def mix(manifest, output):
    ensure_new_directory(output)
    config = validate_manifest(load_json(manifest), manifest.parent)
    if audio_stream(config["voice"]) > config["duration"] + 1 / SAMPLE_RATE:
        raise ValueError(
            "Picture duration would truncate the voice; fix the timeline first"
        )
    for path in ([config["music"]] if config["music"] else []) + [
        cue["file"] for cue in config["cues"]
    ]:
        audio_stream(path)
    with tempfile.TemporaryDirectory(prefix="shorts-mix-") as temporary:
        scratch = Path(temporary)
        stems = scratch / "stems"
        stems.mkdir()
        result = scratch / "result"
        result.mkdir()
        make_stems(config, stems)
        export_stems(stems, result)
        measured = make_master(config, stems, scratch)
        shutil.copyfile(stems / "mix.wav", result / "mix.wav")
        write_json(
            result / "report.json",
            {
                "duration": config["duration"],
                "samples": round(config["duration"] * SAMPLE_RATE),
                "sample_rate": SAMPLE_RATE,
                "target_lufs": config["target_lufs"],
                "measured": measured,
                "cue_count": len(config["cues"]),
                "stems": "Pre-master gains; voice + music + sfx are normalized together in mix.wav.",
            },
        )
        publish_directory(result, output)


def main():
    parser = argparse.ArgumentParser(
        description="Mix narration, ducked music and timed local SFX."
    )
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        mix(args.manifest.resolve(), args.output.absolute())
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"Audio mix failed: {error}", file=sys.stderr)
        return 2
    print(f"Audio mix verified: {args.output / 'mix.wav'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
