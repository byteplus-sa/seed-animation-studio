# Animation Workspace Routing

**The installed catalog and production brief select the owner, not the
repository name.** Read the [shared workspace overlay](workspace-overlay.md)
and [destination routing](../../../contracts/routing.md) before upstream
intake, type recipes, Studio conventions or commands.

## Production Owner

| Intent | Installed route |
| --- | --- |
| Explicit RicksClips kit or an existing kit project | `ricksclips-video`; leave HyperFrames intake and preserve its opt-in Remotion renderer unless conversion is explicitly requested |
| Original narrated editorial illustration or Zelva-inspired story | `illustrated-story-short` plans the creative packet; authorized production hands to `film-production` once |
| Narration-led animated short across visual styles | `narrated-animated-short` plans narration and visual beats; authorized production hands to `film-production` once |
| Film, episode, custom narrative or unspecified registered production | `film-production`; preserve the supplied script, format, medium and selected compatible workflow |
| Reference-led adaptation or remake | `template-factory`; preserve direct-video default, explicit storyboard choice and destination dependency boundaries |
| Delivered production in another language or market | `production-localize`; preserve sources and the explicitly selected subtitle, re-voice or regeneration route |
| Standalone composition, edit, inspection or render | Stay within the requested operation using the consolidated references and pinned workspace commands |

A wordless film does not acquire narration, a style preset or a second intake.
Planning alone does not initialize a project or call providers. Optional
upstream workflows absent from the catalog, including `micro-drama`,
`motion-graphics` and `media-use`, remain unavailable; stored workflow values
do not install them. Do not self-dispatch to `hyperframes` as another owner.

## Brief And State

`project.md` is the canonical production brief. Preserve manifests, approvals,
selected assets, manual timeline edits, task recovery records and `handoff.md`.
Do not overwrite existing `BRIEF.md` or `STORYBOARD.md`, or impose upstream
storyline alternatives and `SPEC.md` as a competing brief.

Without an active `production.json`, keep the existing root `studio/` layout.
With a validated manifest, select the actual unit and its
`units/<unit>/studio/`; multiple units require selection except for supported
aggregate operations. Invalid manifests fail closed. Unit `init` and `sync`
generate hash-bound `BRIEF.md` adapters, not another editable authority;
reconcile modified adapters explicitly. Never rebuild a manual cut during sync.

Use `studio_project.py COMMAND PROJECT --unit ID` for ordinary unit commands.
For `hf` and `record-render`, put `--unit ID` before `PROJECT`.
Follow the [production brief](../../../contracts/production-brief.md),
[versions](../../../contracts/production-versions.md) and
[production policy](../../../contracts/production-policy.md) contracts.
Existing pre-Studio `showcase.json` projects keep their compatibility path.
Named delivery binds the explicit unit render and delivery ID, never the newest
unrelated output. Rendering is not publishing or creative approval.

## Specialist Boundaries

The production owner coordinates `story-development`, `series-continuity`,
`editorial-review`, `sound-post` and `subtitle-sidecars` as needed. Leaves return
their work to that caller. Exact static graphics use `html-graphic-render`;
time-varying compositions use `format.md`, `motion.md`, `look.md` and
`runtimes.md` in this directory. Studio layout lives in `format.md` and the
entrypoint's editable-composition guidance.

Use `seedance-lens-presets`, `seedance-lighting-presets` and
`seedance-fight-choreography` for the corresponding prompt-only direction.
`seed-audio-15-prompt` remains explicitly selected text optimization, never
an implicit audio model switch. Optional `showcase-html` comparison pages
reuse shared support and do not replace Studio or its review evidence.

`story-short-voice` keeps General Story, explicitly selected Roblox-style and
custom authorized voices distinct. Preserve approved words, voice and pace;
open-pace presets are 1.12x and 1.05x respectively, not global defaults.
No enrollment, generation, mixing or processing follows from selecting a
voice or copying the RicksClips kit.

Use [mixing](mixing.md) and `../audio/scripts/` only within separately authorized
audio work. Native sound, independent tails and source masters stay unchanged
by default. No `media-use` entrypoint or provider integration is installed.
Composition work never acquires narrative or acting gates solely because
this workspace serves animation.
