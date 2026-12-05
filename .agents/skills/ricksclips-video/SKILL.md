---
name: ricksclips-video
description: Orchestrate the Three.js and Remotion toon-short kit. Use for explicitly selected RicksClips-style planning, building or review, or an existing kit project. Not a default animation route.
---

# RicksClips Video

A starter kit from a real 2-video project (a 1930s shopping-cart story and a parking-meter story).

## Workspace Scope

This orchestrator owns only an explicitly selected kit project. Preserve the
brief's style, duration, language, framing, stillness and audio locks. The
historical story, camera and lighting recipes below are scoped presets, not
workspace defaults. A deliberate static shot does not fail because an older
reference says to keep moving. Geometry findings still require scoped review.

For planning, return the requested material without installing dependencies,
creating a production or contacting providers. For authorized building, copy
`code/` into the chosen ignored `projects/<production>/` workspace. Never modify
or install dependencies inside this canonical bundle. Follow
[installed routing](../../contracts/routing.md#coordination); do not replace
an existing Studio owner or invent a `production.json` workflow value.

Use [the runtime guide](code/CODE_README.md) for audited, reproducible setup and
documented helper limitations. The kit is a separate renderer, not a promise
of general-purpose rigging or automatic HyperFrames import. Asset generation,
voice enrollment and audio processing require their own authorization.
The bundled mixer normalizes/resamples sound and must not process an exact-copy
audio lock. Preserve quiet or silent work and do not create narration merely
to satisfy the QA tool's default audio expectation.

Confirm source-code, asset, font and voice rights before redistribution.
Historical analysis references to unshipped paths or contact sheets are
background context, not available execution tools or measured evidence.

## What is inside
| Folder | What | Read it when |
|---|---|---|
| `references/01_WORKFLOW.md` | The 4-step method + versions, render, checks | Always first |
| `references/02_STORY_FORMULA.md` | Hook, story arc, details, ending, captions, sound | Writing the script |
| `references/03_CAMERA_GRAMMAR.md` | Measured camera rules (push-ins, travel instead of cutting, framing) | Planning shots |
| `references/04_SHAPE_GUIDE.md` | Character shapes, proportions, line weight | Building/editing characters |
| `references/05_AGENT_TEAM.md` | Ready prompts for the agent team, the director and the judge | Improving a version |
| `references/06_CHECKS.md` | Logic + framing checklists and hard gates | Before every render |
| `references/07_BASIC_LIGHT.md` | Simple light rules | Lighting a scene |
| `references/08_PREMIUM_LIGHT.md` | Premium light: the measure → compare → prompt method, the two light tiers (Lite / Full) and every prompt we used | Making it look premium (always, after v1) |
| `references/09_AUDIO_AND_FINISH.md` | Picture lock, story-independent audio mixing, timed SFX, and rendered-video QA | Preparing audio and checking every final export |
| `library/characters/` | 20 characters (JSON + description) | Casting |
| `library/environments/` | Grocery store, workshop, downtown street, cars, props, base palette | Building the set |
| `code/` | A working mini studio (tested): characters/rig, sets, camera, checkers, premium render with two light tiers (Lite / Full), `render.command` | Building the video — read `code/CODE_README.md` |

## How to work with the user
1. Ask what the story is (or help pick one). Fact-check it, and check nobody has already made the same short.
2. Write the script with `02_STORY_FORMULA.md` (45–65 s, one-sentence hook, no year/"once upon a time" opening).
   - Obtain the final authorized narration and check its word timestamps before locking shot timing. Time important actions and reveals to their words; regenerate the timeline when narration changes.
3. Plan shots with `03_CAMERA_GRAMMAR.md`. Reuse what the kit already has as much as possible: cast from the 20 characters in `library/characters`, build sets from `library/environments` and the code kits (grocery store, 1930s downtown street, cars, parking meters, props). Only build something new when the story really goes somewhere the kit doesn't cover — and build it in the same style.
4. Build with `code/` (see `code/CODE_README.md`): copy `src/videos/01_example`, edit timeline/stage/takes/set. Missing pieces: write them in the same style (flat toon materials, dark ink outlines, white ball heads).
5. Run the checks in `06_CHECKS.md` with code, not by eye. Ask the user where to render: on their own computer (recommended — much faster: `render.command`) or in your cloud sandbox (slow; previews and stills only). Ask which light: Lite, Full, or both to compare (`08_PREMIUM_LIGHT.md`).
6. Lock the picture clock, then prepare audio with `09_AUDIO_AND_FINISH.md`. Use `code/src/engine/tools/audio_mix.py` when mixing local narration, music, and timed SFX. It produces a verified mix and separate stems; never play narration twice when wiring the complete mix into the renderer. Rebuild audio after timing changes.
7. Run `code/src/engine/tools/qa_video.py` on the final encoded video, checking export specs, audio, and frame anomalies. Review findings and use only explicitly approved, reasoned transition/hold exceptions. This supplements, never replaces, the existing geometry gates.
8. Watch the whole preview in actual playback, supplement with contact sheets around critical moments, listen through audible final encoded audio, fix, and keep every version (v1, v2, v3…) in an archive. Contact sheets alone do not verify temporal behavior or sound.
9. The user is the final judge: an agent checks everything word for word; cartoon magic (a chair becoming a cart) is fine.

## Light
Version 2 of this kit includes the premium light from our second video: two tiers, **Lite** (premium light + colour) and **Full** (Lite + sun-following face shading + brush line weight). Recommend trying both on the first preview. After v1, use the method in `08_PREMIUM_LIGHT.md`: measure against the reference, fix the biggest difference, measure again.

Keep the existing visual style and captions by default. Audio and finish tools are optional additions to this shared engine, not a requirement to copy another story's cast, assets, timings, or rendering code. Do not make this skill depend on loading another skill.
