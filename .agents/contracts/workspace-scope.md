# Workspace Scope

## Installed Capabilities

This repository contains exactly the 47 skills listed in the
[catalog](../catalog/skills.json) and [README](../../README.md). It supports
independent prompt writing, story development, boards, motion-design domains,
deterministic graphics, subtitles, review and registered production.

Use the existing `film-production` orchestrator for a selected production
lifecycle and `hyperframes` for routing or resuming composition work. Preserve
their generic names and contracts. Medium and style come from the project
brief; they do not require an animation-only workflow or schema.
Installed capabilities do not establish live provider access, available
assets, or measured end-to-end readiness.

HyperFrames skills use v0.10.15 with three discoverable entrypoints:
`hyperframes`, `hyperframes-cli` and `hyperframes-registry`. Composition,
motion, design, Studio and selectively retained audio helpers now live inside
`hyperframes`. This consolidation does not install `media-use` or change
the retained renderer 0.8.141, production owner, workflow values or privacy
controls. See the [runtime boundary](hyperframes-runtime.md).

`lemo-opuscar` adds an unchanged upstream bootstrap skill for explicitly
selected code-rendered films and reusable visual styles. Its external runtime,
style library and dependencies are not bundled or installed. Follow its
[workspace boundary](lemo-opuscar.md); existing production owners and renderer
choices remain intact.

`narrated-animated-short` and `illustrated-story-short` are opt-in creative
planners that hand authorized production to `film-production`, not new runtime
workflow values. `story-short-voice` serves a scoped narration request.
Their defaults do not override explicit or approved project choices.

`ricksclips-video` is the explicitly selected Three.js/Remotion toon-short kit,
including its own local media helpers. It does not replace HyperFrames or
introduce a registered production workflow value. `seed3d` is a standalone
image-to-3D asset capability, not a rigging or animation service.
Roblox-style narration is a selectable preset inside `story-short-voice`,
not a second discoverable voice skill.

`seedance-character-sheet` adds prompt-only video turnarounds and performance
cards, not static-sheet replacement, generation or Studio video canon support.
Its optional Virtual Portrait handoff remains unavailable; use the destination
routing to report that gap without importing another skill.

Lens, lighting and fictional fight choreography are installed prompt-only
specialists. Seed Audio 1.5 optimization is explicitly selected, text-only
and does not change audio defaults or establish provider access.

`template-factory` adds reference-led adaptations with direct video as the
default and storyboard mode only on request. Its specialized `seed-genjutsu`
transformation handoff remains unavailable. `production-localize` adds
source-preserving target language/market versions through the retained
localization protocol. `showcase-html` exposes the existing shared support
runtime for optional comparisons and pre-Studio canvases, not new production
canvas initialization.

## Deferred Skills

`micro-drama`, `motion-graphics`, `general-video`,
`seedream-character-sheet-cleanup`, `seedance-virtual-portrait`,
`seed-genjutsu`, `microdrama-localize`, `color-grade-palettes` and other format-specific voice
workflows are not installed unless listed in the catalog. No
`animation-production` fork is introduced.

Other names absent from the catalog are also unavailable. Imported references
may retain upstream names as optional composition hints, historical examples,
or source documentation. They do not authorize dispatch, implicit installation
or use of absent helper scripts. Read the destination
[routing table](routing.md) instead. External source links are explanatory
material, not declarations of installed capabilities.

For a request beyond the installed capabilities, report the missing role and
return the supported prompt, specification or handoff. Do not route to a
nonexistent workflow or present a generic prompt as completed production.

## Generic Skill Reuse

Keep capabilities reusable across repositories. The production brief owns
medium, design, anatomy, layout, performance and delivery choices. Preserve
explicit valid choices and actual provider requirements; scoped presets are
not permission to override the brief. Character-performance checks apply
when characters perform, not to unrelated graphics or static assets.

The existing reference and review boundaries remain intact: boards are planning
artifacts, exact text belongs in deterministic graphics, prompting alone does
not establish frame-accurate execution, and playback/listening must support
quality claims.

## Shared Support

The `.agents/scripts/` services and `.agents/contracts/` schemas preserve the
source runtime's request, context, provenance and validation contracts.
They are callable support infrastructure, not extra skills.

- `.agents/support/showcase-html/` retains the selection service, review assets
  and compatibility helpers required by Studio, editorial, delivery APIs and
  the installed `showcase-html` entrypoint; there is one shared implementation.
- `.agents/support/subtitles/` retains the shared subtitle implementation.
- `.agents/support/policy/` retains normative rule-owner references for existing
  request validation without installing their original specialist skills.

Existing workflow values in runtime metadata remain compatible.
`film-production` resolves to the installed generic orchestrator; a name
absent from the catalog does not become installed merely by appearing in a
manifest.

The inherited [production policy](production-policy.md) applies only when the
caller explicitly selects that registered production lifecycle. Standalone
prompt writing remains independent of it.

## Source And Deferred Work

The initial import uses committed Cinema revision
`6c1e782a9f30855a8279a12b140237babb6d36b6`. The three narrated-short additions
and shot-design/editorial updates use merged PR #31 at
`f7b43ff0db816f098a6c618636b9b0c051295137`. The unchanged seven-file
`seedance-character-sheet` bundle uses committed Cinema revision
`e1eeb7424762187f48e8d82470b7aa21f9892413`. No source working-tree changes,
local productions, preferences, credentials or recorded voice assets from
Cinema are included. The separately authorized local RicksClips snapshot adds
Seed3D, the toon kit and its bundled Roblox voice reference. That reference
does not establish enrollment or redistribution rights. See
[source provenance](../../docs/SOURCE_MIGRATION.md).

The generic production, character, outfit, location, performance, setup and
update capabilities are now included with destination portability fixes.
An integrated upstream motion-graphics workflow, general-purpose editable
rigging and live model qualification remain separate work. The toon kit's
procedural rig is specific to its own character system. Test actual production requests
before claiming their execution or visual quality is verified.
