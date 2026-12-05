import json
import math
import re
import shutil
import subprocess
from pathlib import Path

MAX_JSON_BYTES = 1024 * 1024
SAMPLE_RATE = 48000


class InputError(ValueError):
    pass


def reject_constant(value):
    raise ValueError(f"Non-finite JSON value: {value}")


def load_json(path):
    path = Path(path)
    if path.stat().st_size > MAX_JSON_BYTES:
        raise ValueError("JSON input must be at most 1 MiB")
    value = json.loads(path.read_text(encoding="utf-8"), parse_constant=reject_constant)
    if not isinstance(value, dict):
        raise InputError("JSON input must be an object")
    return value


def number(value, label, minimum, maximum):
    if isinstance(value, bool) or not isinstance(value, (float, int)):
        raise InputError(f"{label} must be a number")
    if not math.isfinite(value) or not minimum <= value <= maximum:
        raise ValueError(f"{label} must be between {minimum} and {maximum}")
    return float(value)


def known_keys(value, allowed, label):
    if not isinstance(value, dict):
        raise InputError(f"{label} must be an object")
    unknown = set(value) - set(allowed)
    if unknown:
        raise ValueError(f"Unknown {label} keys: {', '.join(sorted(unknown))}")


def local_file(value, base):
    if not isinstance(value, str) or not value.strip() or "://" in value:
        raise ValueError("Media inputs must be local file paths")
    path = (Path(base) / value).resolve()
    if not path.is_file():
        raise ValueError(f"Media file does not exist: {path}")
    return path


def run(command, timeout=300):
    if not shutil.which(command[0]):
        raise ValueError(f"Required executable not found: {command[0]}")
    result = subprocess.run(
        command, check=False, capture_output=True, text=True, timeout=timeout
    )
    if result.returncode:
        raise ValueError(f"{command[0]} failed:\n{result.stderr[-3000:]}")
    return result


def probe(path):
    result = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-protocol_whitelist",
            "file,pipe",
            "-show_streams",
            "-show_format",
            "-of",
            "json",
            str(path),
        ]
    )
    return json.loads(result.stdout)


def audio_stream(path):
    metadata = probe(path)
    streams = [item for item in metadata["streams"] if item["codec_type"] == "audio"]
    if not streams:
        raise ValueError(f"No audio stream in {path}")
    duration = float(streams[0].get("duration", metadata["format"].get("duration", 0)))
    number(duration, "audio duration", 1 / SAMPLE_RATE, 600)
    return duration


def loudness(path, target=-14):
    result = run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostdin",
            "-protocol_whitelist",
            "file,pipe",
            "-i",
            str(path),
            "-map",
            "0:a:0",
            "-af",
            f"loudnorm=I={target}:TP=-1.5:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ]
    )
    matches = re.findall(r'\{\s*"input_i".*?\}', result.stderr, re.DOTALL)
    if not matches:
        raise ValueError("FFmpeg did not return loudness measurements")
    analysis = json.loads(matches[-1])

    def finite(key):
        value = float(analysis[key])
        return value if math.isfinite(value) else None

    return {
        "integrated_lufs": finite("input_i"),
        "true_peak_db": finite("input_tp"),
        "analysis": analysis,
    }


def ensure_new_directory(path):
    path = Path(path)
    if path.exists() or path.is_symlink():
        raise FileExistsError(f"Output already exists; choose a new version: {path}")
    if not path.parent.is_dir():
        raise ValueError(f"Output parent directory does not exist: {path.parent}")


def publish_directory(source, destination):
    ensure_new_directory(destination)
    shutil.copytree(source, destination)


def write_json(path, value):
    Path(path).write_text(
        json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
