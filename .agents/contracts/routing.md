# Installed Skill Routing

Read [workspace scope](workspace-scope.md) first. This table overrides Cinema
and upstream HyperFrames dispatch instructions in inherited references.
Choose the narrowest installed capability for the requested result.

## Installed Routes

| Intent | Installed capability |
| --- | --- |
| Explicit Lemo-Opuscar film, selected library style or existing project | `lemo-opuscar`; opt-in code-rendered filmmaking, subject to the [workspace boundary](lemo-opuscar.md) |
| Explicit RicksClips-style procedural toon short or existing kit project | `ricksclips-video`; opt-in Three.js/Remotion workflow, not an implicit HyperFrames conversion |
| Seed3D image-to-3D asset, task check or API setup | `seed3d`; preserve its model pin, explicit curl integration and generation authorization |
| Original narrated editorial-illustration or Zelva-inspired short | `illustrated-story-short`; opt-in creative planning, then `film-production` once if production is authorized |
| Original narration-led animated short across visual styles | `narrated-animated-short`; narration cues and visual beats, then `film-production` once if production is authorized |
| Multi-scene or multi-modality registered production | `film-production`; preserve the supplied format, medium and scope |
| Reference-led adaptation or remake | `template-factory`; source video by default, storyboard mode only when explicitly requested; preserve the selected production owner |
| New language or market version of a delivered production | `production-localize`; preserve source masters and choose subtitles, re-voice or regeneration explicitly |
| HyperFrames creation, resume, inspection or scoped composition edit | `hyperframes`; preserve the installed owner and use same-skill references |
| Selected HyperFrames commands and diagnostics | `hyperframes-cli`; retain the pinned runtime and privacy controls |
| Studio layout and collaboration conventions | `hyperframes` with [format](../skills/hyperframes/references/format.md) and [local ownership](../skills/hyperframes/references/animation-workspace.md); preserve manual edits and project authority |
| Save or revise nonsensitive local preferences | `setup`; preference saving is not generation authorization |
| Preview and apply explicitly authorized repository updates | `update`; use the configured destination source and preserve local changes |
| New brief, directing proposal or directing bible | `brief-intake` for shared rules and ordered scenes in chat |
| Premise, outline, treatment or script-led breakdown | `story-development` |
| Scene writing or a requested craft framework | `scene-craft` |
| Character objectives, tactics, listening and performance beats | `acting-direction` |
| Encode supplied performance intent as model-facing cues | `seedance-acting-console`; preserve the performance plan and actual framing |
| Story bible, mutable state and character knowledge | `series-continuity` |
| Geometry-only staging and multi-character placement | `blocking-map` |
| Illustrative stills, textures, cutouts and general image edits | `seedream-prompt` |
| Bounded image repairs with explicit targets | `seedream-edit` |
| Static character identity reference sheets | `seedream-character-sheet`; preserve requested medium, identity and layout |
| Video character turnarounds, animated identity references or performance-card prompts | `seedance-character-sheet`; prompt-only, with caller-owned execution and review |
| Outfit changes on an approved character reference | `seedream-character-outfit`; preserve the parent identity and authorized edit scope |
| Reusable location assets and lighting-state references | `seedream-location-asset`; preserve the requested place and medium |
| Prop identity views and state variants | `seedream-prop-asset` |
| Storyboard prompts and panel planning | `seedream-storyboard` |
| Existing-panel board records, sheets and timed animatics | `scene-board-sheet` |
| Generated-motion prompts, including supported edit and extension briefs | `seedance-prompt` |
| Requested coverage or difficult staging | `seedance-shot-design` |
| Camera moves, framing and static holds | `seedance-camera-presets` |
| Lens, focal length, aperture, sensor or focus direction | `seedance-lens-presets`; visible intent, not unverified API controls |
| Lighting setups, motivated sources and timed light changes | `seedance-lighting-presets`; lighting intent, not a post grade |
| Fictional screen fights and readable staged exchanges | `seedance-fight-choreography`; prompt-only action, reaction and prop continuity |
| Timing, rhythm, holds and transitions in a generated clip | `seedance-pacing-presets` |
| Spoken dialogue direction and multilingual speech constraints | `seedance-prompt-25-dialogue` |
| Literal speech text, delivery tags and narration prompting | `seed-tts-3` |
| Explicit Seed Audio 1.5 soundscape, speech or separation prompt work | `seed-audio-15-prompt`; prompt-only, no media inspection or execution |
| Story-short or Roblox-style narration, voice selection, audition or tag-only revision | `story-short-voice`; selectable General Story, Roblox-style or custom voice; preserve approved words, voice and pace |
| Deterministic composition structure, timeline and media placement | `hyperframes` with [format](../skills/hyperframes/references/format.md) |
| Atomic motion, choreography, transitions and runtime adapters | `hyperframes` with [motion](../skills/hyperframes/references/motion.md) and [runtimes](../skills/hyperframes/references/runtimes.md) |
| Seek-safe transforms, paths, masks and keyframe diagnostics | `hyperframes` with [motion](../skills/hyperframes/references/motion.md) |
| Design hierarchy, typography, palettes and beat planning | `hyperframes` with [look](../skills/hyperframes/references/look.md) and [workspace creative authority](../skills/hyperframes/references/workspace-overlay.md#creative-and-language-authority) |
| Explicitly authorized mixing of placed audio | `hyperframes` with [mixing](../skills/hyperframes/references/mixing.md) and selective `audio/scripts/` helpers; no provider integration |
| Requested component discovery and project-local registry wiring | `hyperframes-registry` |
| Exact static type, logos, layouts and overlays | `html-graphic-render` |
| Scoped media conversion, encoding and editing | `ffmpeg` |
| Explicit prompt QA, strict review or required-rule checks | `prompt-review` |
| Review of an actual Draft, take or cut with playback evidence | `editorial-review`; candidate review does not fabricate a Studio cut snapshot or grant promotion |
| Sound-post plans and actual listening evidence | `sound-post` |
| HTML gallery, before/after comparison or existing legacy canvas | `showcase-html`; shared support commands, optional quick pages for Studio, no new canvas production |
| Locked-text SRT/WebVTT with measured timing | `subtitle-sidecars` |

## Coordination

`film-production` owns a selected registered production lifecycle, regardless
of the requested medium. Do not rename it or introduce new workflow values
for repository branding. `hyperframes` routes production to that owner and
keeps standalone operations scoped to its consolidated composition references.
Keep one canonical brief; do not start a second intake or overwrite manual
work on resume.

Lemo-Opuscar is a separate opt-in renderer, not a replacement production
owner or an automatic route for generic video requests. Read its
[workspace boundary](lemo-opuscar.md) before upstream instructions. Installing
the skill does not authorize runtime downloads, managed-clone resets, provider
calls or audio processing, and does not add a runtime workflow value.

`seedance-character-sheet` writes prompts from selected character designs,
without generation, frame extraction, uploads or asset registration. Static
identity sheets retain `seedream-character-sheet`; state studies remain
explicit and experimental. This import adds no Studio video canon support:
never put MP4 in an image-only `selected_variant` or imply a video card is a
managed Virtual Portrait. The optional `seedance-virtual-portrait` is unavailable
in this repository. Do not import it or imply its handoff ran; return the
supported prompt and disclose the missing capability when that handoff is needed.

The narrated-format skills plan a creative packet, not a replacement lifecycle.
Use them only for the matching intent, preserving an explicit compatible choice
or selected unit workflow. A wordless shot or an ordinary live-action film
keeps its general or specialist route. Planning never starts provider work.
Illustration, caption styling and open-pace voice presets are not global
defaults; approved style, framing, language, wording and speed prevail.
General Story proposes 1.12x; Roblox-style proposes 1.05x only when selected
and pace is open. Neither preset replaces an approved voice or master.

The RicksClips kit is a separate, explicitly selected local renderer. Copy its
code into the chosen ignored production folder before editing or installing
dependencies. Keep its style and timing recipes scoped to that selection.
Existing registered productions retain their owner and Studio state; kit output
is an external candidate, not a fabricated Studio snapshot or delivery record.
Do not add `ricksclips-video` to production workflow enums or silently migrate
an existing project. Provider operations and audio processing need their own
authorization; copying the kit does not authorize them.

Composition-only work can use the consolidated design, format, motion and
runtime references without pretending a specialized upstream workflow is
installed. Do not force narrative or acting requirements onto abstract work.
Reference-led remakes use `template-factory`; delivered language versions use
`production-localize`. Specialized micro-drama and other uncataloged workflows
remain unavailable. Report any missing required role.

`seed-genjutsu` is not installed. Template Factory can plan supported direct
video adaptations and explicit boards with installed specialists, but must
return a bounded handoff for transformations requiring that specialist's
scene-image package. Do not recreate its recipe or silently install it.
`color-grade-palettes` is not installed; keep requested grading separate from
physical lighting and return the look specification to the caller.

The audio optimizer is opt-in for explicitly named Seed Audio 1.5 prompt work.
It does not replace story narration, select an audio model by default, authorize
separation or claim that supplied planning limits establish live API support.

`showcase-html` uses `.agents/support/showcase-html/` as its sole runtime.
Quick comparisons do not create a production manifest or approve a stage.
Existing pre-Studio canvases keep their compatibility path; new productions
remain in Studio. Localization also retains source master, audio and timing
locks unless the chosen route explicitly authorizes changes.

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
renderer. Use consolidated HyperFrames guidance for time-varying compositions and supported
local render tools for execution. Registry downloads and external runtimes
must not be claimed as included assets.

No generated media or rendered animation is approved merely because a tool
returned successfully. Actual images, playback and listening establish
quality; unresolved evidence stays unverified. Publishing, tool installation
and global configuration changes require their own authorization.
