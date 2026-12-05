# Audio and Rendered-Video QA

**Keep the shared engine, existing characters, captions, and Lite/Full looks.**
Add these steps around the existing workflow. They do not require another skill,
an AI generation service, or the bridge story's code or assets.

## Lock the Picture Clock

**Use the final narration and word timings as the timing authority.**

1. Record or obtain authorized narration, then check its word timestamps.
2. Generate the story timeline with the existing `timeline.py` tool.
3. Identify each important noun, action, reveal, and impact in the shot list.
   Let the visual become readable on the word or up to three frames before it.
   This is a timing guide, not a requirement to move every shot earlier.
4. Define SFX cue times in seconds on the final rendered timeline, after any
   time warp. Do not reuse staging-clock times when `WARP` is non-identity.
5. Lock duration and cue timing before mixing. Any later timing change requires
   a new mix and QA pass. Listen through the final encoded video, not just WAVs.

Keep the existing camera grammar. Use a restrained push-in for emphasis, allow
intentional stillness, and inspect moving foreground props for accidental face
occlusion. Do not add camera shake or motion merely to silence a QA warning.

## Mix Local Audio

**The helper mixes supplied files; it does not generate narration, music, or SFX.**
Use original, licensed, or otherwise authorized audio. Check rights separately.

Requirements: Python 3.10+, FFmpeg and ffprobe on `PATH`. The new tools use only
Python's standard library. Run commands from a copied `code/` project root.
Existing unrelated tools may still require their own dependencies.

Place a manifest beside the input files, for example
`public/02_story/mix.json`:

```json
{
  "duration": 60.0,
  "voice": "voice.wav",
  "music": "music.wav",
  "voice_gain_db": 0,
  "music_gain_db": -12,
  "loop_music": true,
  "target_lufs": -14,
  "cues": [
    {"file": "impact.wav", "at": 12.4, "gain_db": -6},
    {"file": "splash.wav", "at": 28.1, "gain_db": -9}
  ]
}
```

Run:

```bash
python3 src/engine/tools/audio_mix.py public/02_story/mix.json public/02_story/audio_v1
```

**Contract:**

- `duration` is the picture length in seconds, greater than zero and at most 600.
  It is converted to the nearest 48 kHz sample. Narration longer than the
  picture is rejected instead of silently truncated.
- `voice` is required. `music` may be omitted or null. `cues` defaults to an
  empty list and supports at most 256 entries.
- File paths resolve relative to the manifest, independent of the command's
  working directory. Only existing local files are accepted.
- Each cue requires `file` and `at`, with `0 <= at < duration`. Cue gain
  defaults to -6 dB. Effects extending past the picture end are trimmed.
- Music defaults to -12 dB input gain and looping. Use a seamless source loop,
  or set `loop_music` to false to pad a short track with silence.
- Narration drives music ducking through a sidechain compressor. SFX do not
  trigger it. Gain in dB is not a guaranteed loudness difference between sources;
  balance unusually loud or quiet source files by listening.
- The master defaults to -14 LUFS, with a -1.5 dBTP normalization target.
  The helper remeasures the result and rejects a deviation exceeding 1 LU
  or a true peak above -1 dBTP.
- Narration is not pitch-shifted or time-stretched. Master normalization can
  change overall level and dynamics.
- Intermediate stems stay in floating-point audio. A stem with true peak above
  0 dBTP is rejected before integer export; reduce its gain or overlapping cues
  instead of relying on normalization to repair already-clipped audio.
- Output is stereo, 48 kHz WAV, exactly the requested sample count. The folder
  contains `mix.wav`, `voice.wav`, `music.wav`, `sfx.wav`, and `report.json`.
  Stems are at pre-master levels; they do not sum exactly to the normalized mix.
- The destination's parent must exist; the destination itself must not.
  Choose a new version instead of overwriting an existing directory.
- Exit code 0 means verified success; 2 means invalid input or processing error.

Wire the complete mix into the story's existing `set.tsx`:

```typescript
export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: null,
  bed: '02_story/audio_v1/mix.wav',
};
```

**Do not also set `AUDIO.voice` when the mix already contains narration.**
The renderer's voice-only toggle cannot remove narration embedded in the bed.
For a silent preview, disable both audio fields in that preview's story setup.
Keep the existing separate voice/bed setup when a finished mix is not needed.

## Check the Encoded Video

**Keep the existing pre-render geometry gates and add post-render media QA.**
The two checks catch different problems.

```bash
python3 src/engine/tools/qa_video.py out/story_v1.mp4 out/story_v1_qa --plan qa_plan.json
```

Supply an explicit plan to verify export dimensions, timing, and approved
transitions. Frame ranges are zero-based and half-open: the start is included,
the end is excluded.

```json
{
  "expected": {
    "width": 1080,
    "height": 1920,
    "fps": 30,
    "duration": 60.0,
    "sample_rate": 48000,
    "channels": 2
  },
  "target_lufs": -14,
  "planned": [
    {
      "start_frame": 130,
      "end_frame": 135,
      "kinds": ["white", "scene_change"],
      "reason": "Approved flash transition after the hook"
    }
  ]
}
```

**Detection and limits:**

- Analyze every decoded frame at reduced resolution, preserving the actual
  frame rate. Supported inputs are 1-120 fps and at most 600 seconds.
- Report near-black/near-white frames, freezes of about 0.4 seconds or longer
  including at the end, and scene-change spikes.
- Verify expected specs when supplied. Without `expected`, the report records
  actual specs but does not certify a particular export resolution.
- Require measurable audio by default, within 1 LU of `target_lufs` and at or
  below -1 dBTP. Check audio/video duration mismatch when stream duration is
  available. `--allow-silent` permits missing or silent audio for previews only;
  it does not waive clipping or loudness problems in audible audio.
- `planned` supports only `black`, `white`, `freeze`, and `scene_change`.
  Each range requires a written reason and applies only to its named kinds.
  A freeze waiver must cover the entire detected freeze. Out-of-range
  annotations are errors, not blanket exemptions.
- The output folder must be new. It contains `report.json` and `report.md`.
  Exit codes: 0 = automated checks pass; 1 = findings require review;
  2 = processing/input failure.

**Treat detections as review candidates, not proof of bad direction.** A deliberate
hold, dark scene, whip pan, or cut can trigger a detector. Review the relevant
frames and obtain approval for a narrowly scoped exception; do not automatically
convert findings into exemptions. These heuristics cannot assess story clarity,
subtle motion defects, factual accuracy, or whether an effect sounds convincing.

Create contact sheets with the existing `sheet.py` tool and inspect the whole
video. Listen for narration clarity, effect timing, clipping, and loop seams.
Do not claim the video is finished from automated QA alone.

## Repeatable Verification

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Tests cover valid and malformed manifests, output collisions, exact audio
length, speech ducking, cue placement, silent and truncated narration, invalid
media, missing audio, planned transitions, and terminal freezes. FFmpeg-dependent
tests are skipped when FFmpeg/ffprobe are unavailable; report such skips rather
than calling them passes.

## Source of the Ideas

This workflow adapts the picture-lock, separate audio stems, ducking, explicit
transition metadata, and finished-video inspection ideas from
[claude-animated-shorts at e3b817b](https://github.com/mromidev/claude-animated-shorts/tree/e3b817b6afc6cd413466d43f11ba31209e034bbf).
The helpers here are story-independent implementations, not copies of the
bridge timeline, score, or reference media. Keep this skill self-contained.
