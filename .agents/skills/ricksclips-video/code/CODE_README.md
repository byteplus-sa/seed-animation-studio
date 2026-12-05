# Reference code — a working mini studio (Three.js + @react-three/fiber + Remotion, TypeScript)

## Run it
1. Copy this complete `code/` directory into an explicitly selected ignored
   production workspace. Do not install or render in the canonical skill bundle.
2. With installation authorized, use Node.js LTS and the included lockfile:
   `npm audit --package-lock-only` then `npm ci --ignore-scripts`. Stop on audit
   findings instead of using force or downgrading the renderer.
3. Run `./node_modules/.bin/tsc --project src/videos/01_example/tsconfig.json --noEmit`
   and `npm run gates`. Build with
   `./node_modules/.bin/remotion bundle src/index.ts --out-dir out/bundle`.
4. Run `npm run still` / `npm run still:full` for Lite/Full frames, or
   `npm run preview` / `npm run preview:full` for the example video. An installed
   Chrome can be selected with Remotion's `--browser-executable` argument.
   Browser downloads also require installation scope.
5. Use `npm run studio` for local editing. The inherited interactive
   `render.command` is retained for compatibility; install audited dependencies
   first, and choose a new output version rather than overwriting prior work.

The reviewed lock resolves Remotion 4.0.548. An approved version-scoped override
uses `ws` 8.23.0 for that renderer to address
[GHSA-37g9-w4hg-h9qr](https://github.com/advisories/GHSA-37g9-w4hg-h9qr).
React 18 runtime uses matching React 18 declarations, and TypeScript explicitly
includes Node and React types. The source's React 19 types did not compile
against Fiber 8; see [Fiber 8 compatibility](https://github.com/pmndrs/react-three-fiber/blob/v8.18.0/readme.md).
Re-audit the lock on upgrade; do not carry the scoped override to unrelated
renderer versions without checking their dependency graph.

Import validation passed type checks, zero-warning geometry gates, bundling,
a one-second silent 540x960/30 fps Lite clip and a Full-lighting frame.
These are technical smoke checks, not full-story or artistic acceptance.

## Make your own video
Copy `src/videos/01_example` to `src/videos/02_my_story`, then edit:
timeline.ts (words + shots; generated from your voice with `src/engine/tools/timeline.py`), stage.ts (who stands where),
takes.ts (camera), set.tsx (which sets/props), look.ts (story mood). Then run render.command and pick it.

| path | what |
|---|---|
| src/engine/chars/charparts.ts | 20 characters (LOOKS, SHAPES), body parts, faces, 16 expressions |
| src/engine/chars/rig.tsx | character rig: poses, walk, grips (cart handle), carrying, gaze, mouth |
| src/engine/kits/grocery/store.tsx | grocery interior + shop front + shopping cart + extras |
| src/engine/kits/downtown/* | 1930s street block (28 shops), cars, parking meters, street clock |
| src/engine/look/draw.ts | procedural textures (brick, tiles, wallpaper, signs, labels, coins, clock…) |
| src/engine/look/look.ts, premium.ts, ink.ts | Premium light + colour (Lite): sun shadows over the whole frame, grade, sunsets, AO (off on faces), outlines |
| src/engine/chars_full/* | Full light: sun-following ball face shading, brush line weight, wedge brows, black glasses (swapped in when REMOTION_LOOK=full) |
| src/engine/render/Video.tsx | Render: lights, post chain (AO > bloom > ink > lens > tone > colour > grade > grain), captions |
| src/engine/core/* | clock (shots/words → frames), staging (paths, cars, seats, auto-gaze) |
| src/engine/camera/* | framing solver + continuous camera "takes" |
| src/engine/check/* | logic checker, framing checker, hard gates |
| src/engine/tools/* | timeline.py (voice words → timeline), sheet.py (contact sheets), align.py, sbs.py |
| src/engine/tools/audio_mix.py | Mix supplied local voice/music/SFX; duck music beneath narration; verify loudness and export stems |
| src/engine/tools/qa_video.py | Inspect encoded video for frame anomalies, audio problems, and export-spec mismatches |
| tests/test_media_tools.py | Unit and FFmpeg integration tests for the audio/QA tools |

Light tiers: see `../references/08_PREMIUM_LIGHT.md`.

## Legacy Helper Limits

The complete source includes historical tools that are not the supported
default render path. `stills.mjs` expects an unshipped `webpack.mjs` and a
Linux Chrome path; `stills.sh` defaults to a composition absent from this kit.
Use the Remotion CLI commands above instead. `align.py` additionally needs
PocketSphinx, assumes English-oriented pronunciation and substitutes unknown
words; never treat its output as verified timing without listening. `sheet.py`
and `sbs.py` need Pillow. These optional dependencies are not installed by the
Node package or by copying this bundle.

`timeline.py` expects checked script markers, nonempty measured word timings
and a local voice file. It can overwrite its output and approximates unmatched
markers, so use a new versioned path and inspect every mapping before rendering.
Do not feed unverified alignment into a locked production timeline.

## Audio and final-output checks

The new tools require Python 3.10+, FFmpeg, and ffprobe, with no additional Python
packages. They are separate from the existing renderer and do not change its
visual style. See `../references/09_AUDIO_AND_FINISH.md` for the manifest and QA
plan schemas, output contracts, and approved-exception rules.

```bash
python3 src/engine/tools/audio_mix.py public/02_story/mix.json public/02_story/audio_v1
python3 src/engine/tools/qa_video.py out/story_v1.mp4 out/story_v1_qa --plan qa_plan.json
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Use new output directories for each version. When playing `mix.wav` through
`AUDIO.bed`, set `AUDIO.voice` to null because the mix already contains narration.
The mixer prepares existing authorized audio; it does not synthesize or purchase
media. Re-run the mix after changing picture timing, and check the final encoded
video even when the WAV already passed its loudness check.
