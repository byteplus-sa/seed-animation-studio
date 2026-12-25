# Seed Animation Studio

A curated library of **47 reusable agent skills** for production, prompting,
assets, composition and review, from pinned Cinema revisions and an explicitly
recorded local RicksClips snapshot, with pinned upstream skill imports.
The repository serves animation use cases; the skills retain their existing
names and reusable contracts. Medium, style and delivery come from the brief.

Generic `film-production` orchestration, consolidated HyperFrames/CLI/registry skills,
asset and performance specialists, setup and update are included. No
animation-only workflow, new production profile or schema is introduced.
Narrated-animation and illustrated-story planners are opt-in creative routes
that hand authorized production to `film-production`. Story-short narration
keeps approved wording, voice and pace; its presets are not workspace defaults.
The opt-in `ricksclips-video` bundle includes a Three.js/Remotion toon kit,
procedural characters, sets, geometry checks, audio mixing and encoded-video QA.
`seed3d` adds image-to-3D assets. Roblox-style narration is a selectable option
inside `story-short-voice`, not a separate voice skill.
`seedance-character-sheet` adds prompt-only video turnarounds and performance
cards, separate from static sheets. It adds no Studio video canon support;
the optional Virtual Portrait handoff is not installed.
Lens, lighting and fictional fight-direction specialists, reference-led
Template Factory, delivered-production localization and HTML comparisons are
included. Seed Audio 1.5 optimization is prompt-only and explicitly selected.
Template Factory's specialized `seed-genjutsu` handoff is not installed.
A specialized upstream motion-graphics workflow and a general-purpose rigging
pipeline are not included. No provider connection or global install is configured.

## Start Here

Follow [Getting Started](docs/GETTING_STARTED.md) for a fresh checkout, skill
discovery, `/setup`, voice selection and choosing a renderer.

Read [the agent contract](.agents/AGENTS.md),
[workspace scope](.agents/contracts/workspace-scope.md) and
[installed routing](.agents/contracts/routing.md).

Use an installed skill directly for prompt-only work. For executable local
helpers, install the pinned Python environment:

```bash
uv sync --locked
uv run python .agents/scripts/validate_workspace.py --offline
uv run python .agents/skills/subtitle-sidecars/scripts/make_subtitles.py --help
uv run python .agents/skills/scene-board-sheet/scripts/scene_board.py --help
uv run python .agents/scripts/studio_project.py --help
```

Python 3.11+ is required. Rendering and media operations additionally need
the relevant installed Node.js, Chrome/Chromium and FFmpeg runtimes.
The inherited Studio wrapper uses HyperFrames `0.8.141`; do not silently
upgrade it or install missing workflow skills.
The HyperFrames skills use **v0.10.15**, with format, motion, design, Studio
and selective audio helpers consolidated under `hyperframes`. New guidance
does not establish compatibility with the retained renderer. The upstream
launcher keeps its `0.9.80` security floor and is not the execution path for
this legacy runtime. See the [runtime boundary](.agents/contracts/hyperframes-runtime.md).

Source model guidance is not live capability evidence. Any generation needs
explicit scope, current exact-model/tool verification and the retained
review, draft, persistence and recovery contracts. No credentials are needed
to write prompts or run offline metadata checks.

**Current 2.6 routes.** Regular `dreamina-seedance-2-6-261215` and Flash
`dreamina-seedance-2-6-flash-261215` use ordinary generation only. Omit
`draft` entirely, including false, and never use `draft_task_id`. Verify
the exact operation, output and access on the chosen route. Flash needs
project-specific access evidence beyond discovery. Keep explicit pins and
the existing unpinned default. Future Draft and promotion support must each
be verified separately.
See [execution profiles](.agents/contracts/seedance-execution-profiles.md) for
verified stages and `.agents/contracts/seedance-constraints.json` for release limits.

### Standalone anime direction

The [anime-production skill ZIP](anime-production.zip) is a separate download,
not an installed Studio skill. It writes look guides, exposure sheets, drawn
effects cues, shot prompts and retake notes; it does not render or edit media.

Extract the archive and keep `anime-production/SKILL.md` alongside its
`references/` directory. An agent can read the entry point directly. Try:
“Give my animator a 12-frame exposure sheet at 24 fps for a runner catching a
baton. Let the sleeve settle after the hand.” Automatic host discovery has
not been verified.

## Skills

### Production And Workspace

| Skill | Purpose |
| --- | --- |
| **lemo-opuscar** | Opt-in code-rendered films and reusable library styles; unchanged upstream bootstrap, with separately authorized runtime setup. |
| **ricksclips-video** | Opt-in Three.js and Remotion toon-short kit with procedural characters, sets, camera and geometry checks, plus local audio mixing and encoded-video QA. |
| **narrated-animated-short** | Plan narration-first animated shorts across visual styles with measured cues, Seedream art, Seedance motion, and playback checks for style, camera and physics. |
| **illustrated-story-short** | Plan original shorts with Seedream character and location art, measured Seed TTS 3 narration and Seedance camera movement. |
| **film-production** | General narrative orchestrator for cinematic shorts, films, shows and custom production, with scoped Studio edits and preserved legacy workflows. |
| **template-factory** | Adapt one video using direct reference by default or storyboard on explicit request, with installed specialists and explicit dependency gaps. |
| **production-localize** | Localize delivered films, shorts and episodes through explicit routes with source preservation and honest language and lip-sync QA. |
| **hyperframes** | Consolidated composition, motion, design, Studio and scoped audio guidance; preserve film-production ownership, opt-in RicksClips and the canonical brief. |
| **hyperframes-cli** | HyperFrames checks, snapshots, previews, renders and diagnostics through the pinned workspace entry; verify newer features before use. |
| **setup** | Interview users and remember safe workspace or production preferences across sessions without starting generation. |
| **update** | Preview Git or staged ZIP updates, preserve local work and preferences, and apply only reviewed changes with backups. |

### Story, Performance And Continuity

| Skill | Purpose |
| --- | --- |
| **brief-intake** | Shape intent-led briefs; hand off footage for native-first, capability-checked analysis while preserving confirmed decisions. |
| **story-development** | Prepare source-preserving premises, treatments, outlines and script-led scene lists without imposing a format formula. |
| **scene-craft** | Apply the five-element dramatic engine when selected, preserving supplied scripts, alternative narrative structures and intended shot duration. |
| **acting-direction** | Plan character intentions, listening and performance beats before shot design; prompt-only direction, with no generation or take approval. |
| **seedance-acting-console** | Encode supplied performance plans as concise Seedance intent, trigger and response cues; preserve framing, restraint and dialogue locks. |
| **seedance-fight-choreography** | Plan fictional screen-fight beats with stable participants, readable reactions and prop continuity; prompt-only, with style explicitly selected and outcome locks preserved. |
| **series-continuity** | Maintain shared story state and character-knowledge continuity with scoped, evidence-backed contradiction audits. |
| **blocking-map** | Tigran's project-agnostic method for giving Seedance character DISPOSITION via a color-coded outline schematic — a "staging reference" (blocking map). |

### Artwork And Boards

| Skill | Purpose |
| --- | --- |
| **seed3d** | Generate pinned Seed3D image-to-3D GLB assets through an explicitly authorized curl request, with offline checks and recovery boundaries. |
| **seedream-prompt** | Write Seedream prompts for synthesized or edited imagery while routing exact typography, pricing, CTA, product grids, logos, and pixel layouts to deterministic graphics. |
| **seedream-edit** | Prepare bounded Seedream image edits with point or bounding-box targets, preserving the selected model and verifying provider and connected-tool support before submission. |
| **seedream-character-sheet** | Writes structured Seedream prompts for three-panel character sheets and identity references. Produces the canonical character turnarounds that Seedance uses as face anchors. |
| **seedream-character-outfit** | Writes Seedream image-to-image prompts that change the outfit on an approved character sheet, with always-worn accessories, a change contract, and identity-drift QA. |
| **seedream-location-asset** | Writes structured Seedream prompts for cinematic location assets and reusable environment sheets. Use for creating locations, interiors, exteriors, set references, or establishing stills. |
| **seedream-prop-asset** | Writes structured Seedream prompts for prop and product identity sheets after the prop threshold and acquisition-first check. Shows front and back views by default, adding a side view when the user asks or the object needs it. Use for held, recurring, story-critical, or scene-variant objects that Seedance must reproduce. |
| **seedream-storyboard** | Create, revise, and optionally generate production-ready cinematic storyboards—from one hero panel with alternatives to a multi-panel continuity sequence—with BytePlus Seedream. Boards are planning and review artifacts, never Seedance references. |
| **scene-board-sheet** | Derive a scene's storyboard record from its shot plan at L1, L2 (default) or L3, register generated and edited panels, plan panel-only repairs, and build annotated sheets, an animatic and a static review page. |

### Generated Motion And Speech

| Skill | Purpose |
| --- | --- |
| **seedance-character-sheet** | Write video turnaround and performance-card prompts from selected character designs, with separate appearance, performance and voice roles; state studies are explicit and experimental. |
| **seedance-prompt** | Seedance prompt composition, ordered references, source-preserving edits and extensions for any selected model. Keep source locks and verify execution settings separately. |
| **seedance-shot-design** | Design requested coverage, resolve difficult staging and preserve the scene’s intended action, sound and source locks. |
| **seedance-camera-presets** | Compose prompt-only camera moves and framing, including optical zoom, Dutch angle, dolly, orbit, FPV, whip pan, and single, two-shot, over-the-shoulder, point-of-view and insert framing. |
| **seedance-lens-presets** | Compose lens, focus and sensor intent as visible targets; scope reliability evidence and offer authorized post alternatives without changing the selected model. |
| **seedance-lighting-presets** | Compose matching Seedream and Seedance lighting direction, motivated sources and timed light changes without assuming an installed grading specialist. |
| **seedance-pacing-presets** | Compose prompt-only rhythm, speed ramps, time-lapse, freeze frame, progressive part-by-part changes and named picture/audio transitions, including match cuts, dissolves, wipes and J/L cuts. |
| **seedance-prompt-25-dialogue** | Direct spoken dialogue for Seedance in any language: native-language check, register and accent, code-switching, and word-scoped repairs. |
| **seed-tts-3** | Author explicitly selected Seed TTS 3 speech with sentence-level tags, pronunciation guidance, multilingual passages and stable dialogue turns; no API calls or audio generation. |
| **seed-audio-15-prompt** | Repository-managed, prompt-only optimization for explicitly selected Seed Audio 1.5 speech, soundscapes, visual-script conversion and stem separation; no API execution. |
| **story-short-voice** | Write or synthesize story narration with selectable General Story, Roblox-style or custom authorized voice, preserving approved wording and pace. |

### Registry Components

| Skill | Purpose |
| --- | --- |
| **hyperframes-registry** | Find and wire editable registry blocks and components; preserve privacy and verify compatibility with the retained renderer. |

Composition guidance is under `hyperframes/references/`: `format.md`,
`motion.md`, `look.md`, `runtimes.md` and `mixing.md`. Read
[workspace rules](.agents/skills/hyperframes/references/workspace-overlay.md)
and [local routing](.agents/skills/hyperframes/references/animation-workspace.md)
first. Audio helpers live under `hyperframes/audio/`; `media-use` is not
installed, and native audio needs no automatic finishing.

### Finishing And Review

| Skill | Purpose |
| --- | --- |
| **ffmpeg** | Video and audio processing with FFmpeg. Use for format conversion, resizing, compression, audio extraction, and preparing assets for editing and assembly. Covers converting GIF to MP4, resizing video, extracting audio, compressing files, and any media transformation task. |
| **html-graphic-render** | Author and render exact-size static posters, cards, product grids, UI, and transparent overlays from one project-local HTML entrypoint with CSS/SVG dependencies, exact-copy checks, and schema-valid provenance. |
| **prompt-review** | Review BytePlus prompts in strict review_mode or for explicit review/required rules; default generation uses minimal inline preflight without full checklists. |
| **editorial-review** | Review actual cuts and explicit edit snapshots for coverage, pacing and continuity without applying Studio edits. |
| **sound-post** | Write edit-bound sound cue sheets, mix decisions and honest listening evidence without generating or mixing media. |
| **showcase-html** | Build optional static comparisons and maintain existing pre-Studio canvases using the single shared support runtime. |
| **subtitle-sidecars** | Write multilingual SRT/WebVTT from locked text and measured timing using the retained shared subtitle engine. |

## Layout

```text
.agents/
  AGENTS.md
  skills/       Canonical 47 discoverable bundles
  contracts/    Scope, execution boundaries and schemas
  scripts/      Shared validation, registry, boards and Studio support
  support/      Legacy implementation dependencies, not extra skills
  catalog/      Classification, source provenance and integrity hashes
.claude/
  skills/       Relative aliases into .agents/skills
tests/          Bootstrap and portable source regression tests
```

The subtitle wrapper uses `.agents/support/subtitles/`. Studio's selection
service and review assets live in `.agents/support/showcase-html/`.
The installed `showcase-html` skill reuses that support runtime; the legacy
`microdrama-subtitles` skill remains uninstalled. Existing runtime workflow
values stay compatible; dispatch requires a cataloged skill.

### Lemo-Opuscar

Select `lemo-opuscar` explicitly, for example:
"Use Lemo-Opuscar to plan a 45-second Isometric Infographic explainer."
The upstream skill and setup script are pinned and unchanged. The separately
downloaded library offers 99 styles; it is not installed by adding this skill.
Runtime setup, dependency downloads and rendering require their own scope.

Read the [workspace boundary](.agents/contracts/lemo-opuscar.md) before use.
Keep runtime files and film outputs under ignored `projects/`; preserve
existing production ownership and audio choices. The bootstrap follows upstream
`main` and can reset managed clones, so a pinned skill is not a pinned runtime.
Commercial/client films are permitted by upstream's additional permission;
commercial redistribution of the documentation has separate terms in the
[license notices](THIRD_PARTY_NOTICES.md).

### RicksClips And Voice Selection

Use `ricksclips-video` only for the selected toon kit or an existing kit
project. Copy its `code/` into `projects/<production>/` before installation,
editing or rendering; keep the canonical bundle unchanged. It is not a
HyperFrames migration or a new `production.json` workflow value.

For narration, select **General Story**, **Roblox-style**, or a **custom
authorized voice** through `story-short-voice`. Style and voice identity are
separate. Approved voice/speed wins over every preset; no automatic enrollment
or synthesis follows from selection.

The maintainer confirmed permission to redistribute the copied kit and MP3.
This does not authorize new voice enrollment or relicense imported materials.
The Seed3D helper retains its API-evidence limits and does not establish live
account access. See [migration details](docs/SOURCE_MIGRATION.md).

## Verification

The [CI workflow](.github/workflows/ci.yml) runs on pushes and pull requests to
`main`. It validates Python 3.11/3.14, audits dependencies and smoke-tests the
Remotion kit in a disposable copy. No model credentials or paid generation
are used. The following commands cover local checks:

```bash
uv run python -B -m unittest discover -s tests -v
uv run python .agents/scripts/validate_workspace.py --offline
uv run python .agents/scripts/sync_catalog.py --refresh-integrity
uv run ruff check .agents/scripts tests \
  .agents/skills/scene-board-sheet/scripts \
  .agents/skills/subtitle-sidecars/scripts
uv run mypy .agents/scripts
uv run mypy .agents/skills/scene-board-sheet/scripts
uv run mypy .agents/skills/subtitle-sidecars/scripts
uv run python -m compileall -q .agents tests
node --test .agents/skills/hyperframes/scripts/*.test.mjs \
  .agents/skills/hyperframes/scripts/lib/*.test.mjs \
  .agents/skills/hyperframes/audio/scripts/*.test.mjs \
  .agents/skills/hyperframes/audio/scripts/lib/*.test.mjs
bash -n .agents/skills/seed3d/scripts/seed3d.sh
uv run python -B -m unittest discover -s .agents/skills/seed3d/tests -v
uv run python -B -m unittest discover -s .agents/skills/ricksclips-video/code/tests -v
git diff --check
```

Metadata validation, structural tests and successful renders do not establish
visual quality or live model support. Browser/media-dependent tests must
report unavailable prerequisites explicitly. Keep temporary outputs outside
the repository and user production assets under ignored `projects/`.

## Provenance And Remaining Work

See [source migration](docs/SOURCE_MIGRATION.md) for the exact revisions,
allowlist, adaptations and retained upstream notices.

Keep generic capabilities generic. Changes for a demonstrated brief conflict
should be reusable fixes, not animation-specific forks. Additional voice
formats, specialized transformation packages and a specialized motion-graphics
workflow remain outside the selected set. Imports use pinned Cinema source,
not its uncommitted work. See the capability expansion in the migration notes
for the seven explicitly added skills and destination adaptations.

## License

Original contributions are available under [MIT](LICENSE). Imported code,
skills, fonts and media retain their applicable terms. See
[third-party notices](THIRD_PARTY_NOTICES.md) for provenance, redistribution
confirmation and voice-use boundaries.
