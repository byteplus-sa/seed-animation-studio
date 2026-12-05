# Animation Skill Routing

Read [workspace scope](workspace-scope.md) first. This table overrides Cinema
and upstream HyperFrames dispatch instructions in inherited references.
Choose the narrowest installed capability for the requested result.

## Installed Routes

| Intent | Installed capability |
| --- | --- |
| New brief or directing proposal | `brief-intake` |
| Premise, outline, treatment or script-led breakdown | `story-development` |
| Scene writing or a requested craft framework | `scene-craft` |
| Character objectives, tactics, listening and performance beats | `acting-direction` |
| Story bible, mutable state and character knowledge | `series-continuity` |
| Geometry-only staging and multi-character placement | `blocking-map` |
| Illustrative stills, textures, cutouts and general image edits | `seedream-prompt` |
| Bounded image repairs with explicit targets | `seedream-edit` |
| Prop identity views and state variants | `seedream-prop-asset` |
| Storyboard prompts and panel planning | `seedream-storyboard` |
| Existing-panel board records, sheets and timed animatics | `scene-board-sheet` |
| Generated-motion prompts, including supported edit and extension briefs | `seedance-prompt` |
| Requested coverage or difficult staging | `seedance-shot-design` |
| Camera moves, framing and static holds | `seedance-camera-presets` |
| Timing, rhythm, holds and transitions in a generated clip | `seedance-pacing-presets` |
| Spoken dialogue direction and multilingual speech constraints | `seedance-prompt-25-dialogue` |
| Literal speech text, delivery tags and narration prompting | `seed-tts-3` |
| Deterministic composition structure, timeline and media placement | `hyperframes-core` |
| Atomic motion, choreography, transitions and runtime adapters | `hyperframes-animation` |
| Seek-safe transforms, paths, masks and keyframe diagnostics | `hyperframes-keyframes` |
| Design hierarchy, typography, palettes and beat planning | `hyperframes-creative` |
| Explicitly authorized mixing of placed audio | `hyperframes-audio` |
| Requested component discovery and project-local registry wiring | `hyperframes-registry` |
| Exact static type, logos, layouts and overlays | `html-graphic-render` |
| Scoped media conversion, encoding and editing | `ffmpeg` |
| Explicit prompt QA, strict review or required-rule checks | `prompt-review` |
| Review of an actual cut with playback evidence | `editorial-review` |
| Sound-post plans and actual listening evidence | `sound-post` |
| Locked-text SRT/WebVTT with measured timing | `subtitle-sidecars` |

## Coordination

For an animated story, the caller may sequence brief, story, supplied character
references, boards and generated-motion prompting within the requested scope.
For motion graphics, the caller may compose the installed design, core,
animation and keyframe domains. Neither path is an installed production
orchestrator. Do not force narrative or acting requirements onto abstract work.

Character creation requiring a dedicated model-sheet workflow, reference-led
remakes, optional localization packages and complete production automation
require a separately authorized adaptation. Report the missing role instead
of invoking an excluded skill.

Leaf skills return their work to the caller. Composition hints do not make a
sibling skill mandatory. Use only assets and tools actually available.
Do not install upstream workflow skills or call absent helper scripts.

## Execution And Evidence

Prompt-only work remains writing-only. Follow
[generation access](generation-access.md) before any provider operation and
[execution profiles](seedance-execution-profiles.md) for exact model/operation
and draft controls. Resolve current tool support rather than inferring it from
a model name or a copied example. Recover existing submitted operations;
connection loss is not permission to submit again through another transport.

For explicitly selected registered production, use
[production policy](production-policy.md), the request registry and scoped
Studio services. Retained serialized workflow names do not select missing
skills. Preserve manual edits and existing approvals.

Deterministic graphics are a distinct route, not a provider fallback.
`html-graphic-render` renders static artwork; it is not a general animation
renderer. Use HyperFrames domains for time-varying compositions and supported
local render tools for execution. Registry downloads and external runtimes
must not be claimed as included assets.

No generated media or rendered animation is approved merely because a tool
returned successfully. Actual images, playback and listening establish
quality; unresolved evidence stays unverified. Publishing, tool installation
and global configuration changes require their own authorization.
