# Seed Animation Studio

An animation-focused library of **29 agent skills** for AI animated shorts and
deterministic motion graphics, copied from a pinned Seed Cinema Studio revision.

This initial release contains reusable specialists and their support code.
It does **not** include a complete animation-production orchestrator, a
vendored motion-graphics workflow, or an editable character-rigging pipeline.
No provider connection or global skill installation is configured.

## Start Here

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

Source model guidance is not live capability evidence. Any generation needs
explicit scope, current exact-model/tool verification and the retained
review, draft, persistence and recovery contracts. No credentials are needed
to write prompts or run offline metadata checks.

## Skills

### Story, Performance And Continuity

| Skill | Purpose |
| --- | --- |
| **brief-intake** | Shape intent-led briefs; hand off footage for native-first, capability-checked analysis while preserving confirmed decisions. |
| **story-development** | Prepare source-preserving premises, treatments, outlines and script-led scene lists without imposing a format formula. |
| **scene-craft** | Apply the five-element dramatic engine when selected, preserving supplied scripts, alternative narrative structures and intended shot duration. |
| **acting-direction** | Plan character intentions, listening and performance beats before shot design; prompt-only direction, with no generation or take approval. |
| **series-continuity** | Maintain shared story state and character-knowledge continuity with scoped, evidence-backed contradiction audits. |
| **blocking-map** | Tigran's project-agnostic method for giving Seedance character DISPOSITION via a color-coded outline schematic — a "staging reference" (blocking map). |

### Artwork And Boards

| Skill | Purpose |
| --- | --- |
| **seedream-prompt** | Write Seedream prompts for synthesized or edited imagery while routing exact typography, pricing, CTA, product grids, logos, and pixel layouts to deterministic graphics. |
| **seedream-edit** | Prepare bounded Seedream image edits with point or bounding-box targets, preserving the selected model and verifying provider and connected-tool support before submission. |
| **seedream-prop-asset** | Writes structured Seedream prompts for prop and product identity sheets after the prop threshold and acquisition-first check. Shows front and back views by default, adding a side view when the user asks or the object needs it. Use for held, recurring, story-critical, or scene-variant objects that Seedance must reproduce. |
| **seedream-storyboard** | Create, revise, and optionally generate production-ready cinematic storyboards—from one hero panel with alternatives to a multi-panel continuity sequence—with BytePlus Seedream. Boards are planning and review artifacts, never Seedance references. |
| **scene-board-sheet** | Derive a scene's storyboard record from its shot plan at L1, L2 (default) or L3, register generated and edited panels, plan panel-only repairs, and build annotated sheets, an animatic and a static review page. |

### Generated Motion And Speech

| Skill | Purpose |
| --- | --- |
| **seedance-prompt** | Use unified 2.5-based composition with reference, edit, extension and staging guidance for any selected Seedance model; preserve source locks and caller-owned execution. |
| **seedance-shot-design** | Design requested coverage, resolve difficult staging and preserve the scene’s intended action, sound and source locks. |
| **seedance-camera-presets** | Compose prompt-only camera moves and framing, including optical zoom, Dutch angle, dolly, orbit, FPV, whip pan, and single, two-shot, over-the-shoulder, point-of-view and insert framing. |
| **seedance-pacing-presets** | Compose prompt-only rhythm, speed ramps, time-lapse, freeze frame, progressive part-by-part changes and named picture/audio transitions, including match cuts, dissolves, wipes and J/L cuts. |
| **seedance-prompt-25-dialogue** | Direct spoken dialogue for Seedance in any language: native-language check, register and accent, code-switching, and word-scoped repairs. |
| **seed-tts-3** | Author explicitly selected Seed TTS 3 speech with sentence-level tags, pronunciation guidance, multilingual passages and stable dialogue turns; no API calls or audio generation. |

### Motion Graphics

| Skill | Purpose |
| --- | --- |
| **hyperframes-core** | Composition contract for renderable HTML video — timing data-attributes, clips, tracks, sub-compositions, variables, determinism rules, and validation. |
| **hyperframes-animation** | Atomic motion rules, multi-phase scene blueprints, transitions, and the seven runtime adapters (GSAP, Lottie, Three.js, Anime.js, CSS, WAAPI, TypeGPU). |
| **hyperframes-keyframes** | Seek-safe 2D/3D keyframes — punch-ins, camera moves, Ken Burns, match-cut handoffs, masks, SVG morph/draw, and runtime-specific APIs. |
| **hyperframes-creative** | Non-animation creative direction — design specs, palettes, typography, narration, beat planning, audio-reactive visuals, and brand style. |
| **hyperframes-audio** | Mixing audio already placed in a composition — fades, crossfades, ducking, effect chains, automation envelopes, and submix buses. |
| **hyperframes-registry** | Search, install, and wire hosted registry blocks and components into compositions before hand-building named visuals. |

### Finishing And Review

| Skill | Purpose |
| --- | --- |
| **ffmpeg** | Video and audio processing with FFmpeg. Use for format conversion, resizing, compression, audio extraction, and preparing assets for editing and assembly. Covers converting GIF to MP4, resizing video, extracting audio, compressing files, and any media transformation task. |
| **html-graphic-render** | Author and render exact-size static posters, cards, product grids, UI, and transparent overlays from one project-local HTML entrypoint with CSS/SVG dependencies, exact-copy checks, and schema-valid provenance. |
| **prompt-review** | Review BytePlus prompts in strict review_mode or for explicit review/required rules; default generation uses minimal inline preflight without full checklists. |
| **editorial-review** | Review actual cuts and explicit edit snapshots for coverage, pacing and continuity without applying Studio edits. |
| **sound-post** | Write edit-bound sound cue sheets, mix decisions and honest listening evidence without generating or mixing media. |
| **subtitle-sidecars** | Write multilingual SRT/WebVTT from locked text and measured timing using the retained shared subtitle engine. |

## Layout

```text
.agents/
  AGENTS.md
  skills/       Canonical 29 discoverable bundles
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
Their original workflow skills are not installed. Runtime compatibility
fields may retain source-workspace names without making them dispatch targets.

## Verification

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
git diff --check
```

Metadata validation, structural tests and successful renders do not establish
visual quality or live model support. Browser/media-dependent tests must
report unavailable prerequisites explicitly. Keep temporary outputs outside
the repository and user production assets under ignored `projects/`.

## Provenance And Remaining Work

See [source migration](docs/SOURCE_MIGRATION.md) for the exact revision,
allowlist, adaptations and retained upstream notices.

The adapted production orchestrator, character/outfit/environment workflows,
additional voice formats, source-video remakes and full motion-graphics
integration remain separate work. Cinema's uncommitted illustrated-story
workflows are deliberately excluded. Nothing was removed from Cinema.
