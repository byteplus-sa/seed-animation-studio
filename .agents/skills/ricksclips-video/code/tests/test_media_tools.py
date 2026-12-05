import importlib
import json
import math
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from fractions import Fraction
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / "src" / "engine" / "tools"
sys.path.insert(0, str(TOOLS))
audio_mix = importlib.import_module("audio_mix")
qa_video = importlib.import_module("qa_video")
media_common = importlib.import_module("media_common")


def write_tone(path, duration, active=None, frequency=440):
    with wave.open(str(path), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(48000)
        samples = []
        for index in range(round(duration * 48000)):
            time = index / 48000
            enabled = active is None or active[0] <= time < active[1]
            value = 12000 * math.sin(math.tau * frequency * time) if enabled else 0
            samples.append(struct.pack("<h", round(value)))
        output.writeframes(b"".join(samples))


def rms(path, start, end):
    result = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-nostdin", "-i", str(path),
            "-ss", str(start), "-t", str(end - start),
            "-map", "0:a:0", "-c:a", "pcm_f64le", "-f", "f64le", "pipe:1",
        ],
        check=True,
        capture_output=True,
        timeout=30,
    )
    values = [value for (value,) in struct.iter_unpack("<d", result.stdout)]
    return math.sqrt(sum(value * value for value in values) / len(values))


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.voice = self.root / "voice with spaces.wav"
        write_tone(self.voice, 1)
        self.manifest = {"duration": 1, "voice": self.voice.name}

    def test_voice_only_manifest_is_valid(self):
        config = audio_mix.validate_manifest(self.manifest, self.root)
        self.assertEqual(config["voice"], self.voice.resolve())
        self.assertEqual(config["cues"], [])

    def test_empty_manifest_is_rejected(self):
        with self.assertRaises(ValueError):
            audio_mix.validate_manifest({}, self.root)

    def test_invalid_duration_is_rejected(self):
        for value in (None, True, -1, 0, float("nan"), float("inf"), 601):
            with self.subTest(value=value), self.assertRaises(ValueError):
                audio_mix.validate_manifest(
                    {**self.manifest, "duration": value}, self.root
                )

    def test_missing_voice_is_rejected(self):
        with self.assertRaises(ValueError):
            audio_mix.validate_manifest(
                {**self.manifest, "voice": "missing.wav"}, self.root
            )

    def test_unknown_settings_are_rejected(self):
        with self.assertRaises(ValueError):
            audio_mix.validate_manifest(
                {**self.manifest, "music_gian_db": -12}, self.root
            )

    def test_cue_outside_picture_is_rejected(self):
        for time in (-1, 1, float("nan")):
            manifest = {
                **self.manifest,
                "cues": [{"file": self.voice.name, "at": time}],
            }
            with self.subTest(time=time), self.assertRaises(ValueError):
                audio_mix.validate_manifest(manifest, self.root)

    def test_malformed_cues_are_rejected(self):
        invalid_cues: tuple[object, ...] = (
            None,
            "noise.wav",
            [None],
            [{"file": self.voice.name}],
            [{}] * 257,
        )
        for cues in invalid_cues:
            with self.subTest(cues=cues), self.assertRaises(ValueError):
                audio_mix.validate_manifest({**self.manifest, "cues": cues}, self.root)

    def test_large_json_is_rejected(self):
        path = self.root / "large.json"
        path.write_text(" " * (media_common.MAX_JSON_BYTES + 1))
        with self.assertRaises(ValueError):
            media_common.load_json(path)

    def test_non_object_and_nonfinite_json_are_rejected(self):
        for text in ("null", "[]", '{"duration": NaN}'):
            path = self.root / "invalid.json"
            path.write_text(text)
            with self.subTest(text=text), self.assertRaises(ValueError):
                media_common.load_json(path)

    def test_output_collision_leaves_existing_file_unchanged(self):
        destination = self.root / "existing"
        destination.mkdir()
        marker = destination / "keep.txt"
        marker.write_text("existing work")
        with self.assertRaises(FileExistsError):
            media_common.publish_directory(self.root, destination)
        self.assertEqual(marker.read_text(), "existing work")


class FrameAnalysisTests(unittest.TestCase):
    def frame(self, index, luma=100, difference=4, score=0):
        return {
            "frame": index,
            "luma": luma,
            "difference": difference,
            "scene_score": score,
        }

    def analyze(self, frames, planned=None):
        return qa_video.analyze_frames(frames, planned or [], freeze_frames=3)

    def test_empty_decode_is_an_error(self):
        with self.assertRaises(ValueError):
            self.analyze([])

    def test_one_frame_is_not_a_freeze(self):
        self.assertEqual(self.analyze([self.frame(0)])["findings"], [])

    def test_freeze_at_end_of_video_is_reported(self):
        frames = [self.frame(0)] + [
            self.frame(index, difference=0) for index in range(1, 4)
        ]
        findings = self.analyze(frames)["findings"]
        self.assertIn({"kind": "freeze", "start_frame": 0, "end_frame": 4}, findings)

    def test_black_white_and_scene_changes_are_detected(self):
        frames = [
            self.frame(0, luma=16),
            self.frame(1, luma=235, score=80),
            self.frame(2),
        ]
        kinds = {finding["kind"] for finding in self.analyze(frames)["findings"]}
        self.assertEqual(kinds, {"black", "white", "scene_change"})

    def test_plan_waives_only_named_kind_inside_half_open_range(self):
        plan = [
            {"start_frame": 1, "end_frame": 2, "kinds": ["white"], "reason": "flash"}
        ]
        frames = [
            self.frame(0),
            self.frame(1, luma=235, score=80),
            self.frame(2, luma=235),
        ]
        findings = self.analyze(frames, plan)["findings"]
        self.assertIn({"kind": "white", "start_frame": 2, "end_frame": 3}, findings)
        self.assertIn(
            {"kind": "scene_change", "start_frame": 1, "end_frame": 2}, findings
        )
        self.assertNotIn({"kind": "white", "start_frame": 1, "end_frame": 2}, findings)

    def test_freeze_needs_a_full_span_waiver(self):
        frames = [self.frame(index, difference=0) for index in range(4)]
        partial = [
            {"start_frame": 0, "end_frame": 2, "kinds": ["freeze"], "reason": "hold"}
        ]
        full = [{**partial[0], "end_frame": 4}]
        self.assertTrue(self.analyze(frames, partial)["findings"])
        self.assertEqual(self.analyze(frames, full)["findings"], [])

    def test_plan_requires_reason_and_valid_boundaries(self):
        for item in (
            {"start_frame": 0, "end_frame": 2, "kinds": ["white"]},
            {"start_frame": 2, "end_frame": 1, "kinds": ["white"], "reason": "flash"},
            {
                "start_frame": 0,
                "end_frame": 1,
                "kinds": ["anything"],
                "reason": "flash",
            },
        ):
            with self.subTest(item=item), self.assertRaises(ValueError):
                qa_video.validate_plan({"planned": [item]})

    def test_invalid_expected_spec_is_rejected(self):
        with self.assertRaises(ValueError):
            qa_video.validate_plan({"expected": {"fps": 0}})

    def test_truncated_metadata_is_rejected(self):
        with self.assertRaises(ValueError):
            list(qa_video.parse_frame_metadata(["frame:0 pts:0 pts_time:0\n"]))


@unittest.skipUnless(
    shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required"
)
class MediaIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="shorts-media-test-")
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)

    def command(self, script, *arguments):
        return subprocess.run(
            [sys.executable, str(TOOLS / script), *map(str, arguments)],
            check=False,
            capture_output=True,
            text=True,
            timeout=120,
        )

    def test_cli_mix_has_exact_length_stems_ducking_and_timed_cues(self):
        write_tone(self.root / "voice track.wav", 3, active=(1, 2))
        write_tone(self.root / "music.wav", 1, frequency=220)
        write_tone(self.root / "effect.wav", 0.1, frequency=880)
        config = self.root / "mix.json"
        config.write_text(
            json.dumps(
                {
                    "duration": 3,
                    "voice": "voice track.wav",
                    "music": "music.wav",
                    "cues": [{"file": "effect.wav", "at": 2.5, "gain_db": -6}],
                }
            )
        )
        output = self.root / "mixed audio"
        result = self.command("audio_mix.py", config, output)
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ("mix", "voice", "music", "sfx"):
            stream = media_common.probe(output / f"{name}.wav")["streams"][0]
            self.assertEqual(int(stream["sample_rate"]), 48000)
            self.assertEqual(stream["channels"], 2)
            self.assertEqual(stream["codec_name"], "pcm_s24le")
            frames = (
                stream["duration_ts"]
                * Fraction(stream["time_base"])
                * int(stream["sample_rate"])
            )
            self.assertEqual(frames, 144000, name)
        self.assertLess(
            rms(output / "music.wav", 1.3, 1.8),
            rms(output / "music.wav", 0.3, 0.8) * 0.6,
        )
        self.assertGreater(rms(output / "music.wav", 2.7, 2.9), 0)
        self.assertEqual(rms(output / "sfx.wav", 2.0, 2.4), 0)
        self.assertGreater(rms(output / "sfx.wav", 2.5, 2.6), 0)
        report = json.loads((output / "report.json").read_text())
        self.assertLessEqual(report["measured"]["true_peak_db"], -1)
        self.assertAlmostEqual(report["measured"]["integrated_lufs"], -14, delta=1)

    def test_voice_only_mix_succeeds(self):
        write_tone(self.root / "voice.wav", 1)
        config = self.root / "mix.json"
        config.write_text(json.dumps({"duration": 1, "voice": "voice.wav"}))
        result = self.command("audio_mix.py", config, self.root / "out")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_voice_truncation_is_rejected_without_partial_output(self):
        write_tone(self.root / "voice.wav", 2)
        config = self.root / "mix.json"
        config.write_text(json.dumps({"duration": 1, "voice": "voice.wav"}))
        result = self.command("audio_mix.py", config, self.root / "out")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("voice", result.stderr.lower())
        self.assertFalse((self.root / "out").exists())

    def test_silent_mix_is_rejected_without_partial_output(self):
        write_tone(self.root / "voice.wav", 1, active=(0, 0))
        config = self.root / "mix.json"
        config.write_text(json.dumps({"duration": 1, "voice": "voice.wav"}))
        result = self.command("audio_mix.py", config, self.root / "out")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse((self.root / "out").exists())

    def test_stem_clipping_is_rejected_before_integer_export(self):
        write_tone(self.root / "voice.wav", 1)
        config = self.root / "mix.json"
        config.write_text(
            json.dumps({"duration": 1, "voice": "voice.wav", "voice_gain_db": 12})
        )
        result = self.command("audio_mix.py", config, self.root / "out")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("clip", result.stderr.lower())
        self.assertFalse((self.root / "out").exists())

    def make_video(self, source="color=c=green:s=64x96:r=30:d=1"):
        video = self.root / "video with spaces.mp4"
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                source,
                "-an",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                str(video),
            ],
            check=True,
            capture_output=True,
            timeout=30,
        )
        return video

    def test_qa_detects_missing_audio_and_terminal_freeze(self):
        video = self.make_video()
        result = self.command("qa_video.py", video, self.root / "qa")
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads((self.root / "qa" / "report.json").read_text())
        self.assertIn("missing_audio", report["errors"])
        self.assertEqual(report["frames"]["count"], 30)
        self.assertIn("freeze", {item["kind"] for item in report["frames"]["findings"]})

    def test_qa_allows_explicit_silent_preview_and_planned_hold(self):
        video = self.make_video()
        plan = self.root / "plan.json"
        plan.write_text(
            json.dumps(
                {
                    "expected": {"width": 64, "height": 96, "fps": 30, "duration": 1},
                    "planned": [
                        {
                            "start_frame": 0,
                            "end_frame": 30,
                            "kinds": ["freeze"],
                            "reason": "intentional title hold",
                        }
                    ],
                }
            )
        )
        result = self.command(
            "qa_video.py", video, self.root / "qa", "--plan", plan, "--allow-silent"
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_qa_reports_wrong_export_dimensions(self):
        video = self.make_video()
        plan = self.root / "plan.json"
        plan.write_text(json.dumps({"expected": {"width": 1080}}))
        result = self.command("qa_video.py", video, self.root / "qa", "--plan", plan)
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads((self.root / "qa" / "report.json").read_text())
        self.assertIn("width_mismatch", report["errors"])

    def test_bad_media_exits_with_error_without_publishing(self):
        bad = self.root / "invalid.mp4"
        bad.write_text("not a video")
        result = self.command("qa_video.py", bad, self.root / "qa")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse((self.root / "qa").exists())

    def test_mix_mux_and_final_audio_video_qa_succeed_end_to_end(self):
        write_tone(self.root / "voice.wav", 3)
        config = self.root / "mix.json"
        config.write_text(json.dumps({"duration": 3, "voice": "voice.wav"}))
        mixed = self.command("audio_mix.py", config, self.root / "audio")
        self.assertEqual(mixed.returncode, 0, mixed.stderr)
        video = self.root / "final.mp4"
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "testsrc2=s=64x96:r=30:d=3",
                "-i",
                str(self.root / "audio" / "mix.wav"),
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-shortest",
                str(video),
            ],
            check=True,
            capture_output=True,
            timeout=30,
        )
        result = self.command("qa_video.py", video, self.root / "qa")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        report = json.loads((self.root / "qa" / "report.json").read_text())
        self.assertTrue(report["passed"])
        self.assertEqual(report["frames"]["count"], 90)
        self.assertAlmostEqual(report["audio"]["integrated_lufs"], -14, delta=1)


if __name__ == "__main__":
    unittest.main()
