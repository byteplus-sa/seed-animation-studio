# Source Migration

## Source

- Repository: [byteplus-sa/seed-cinema-studio](https://github.com/byteplus-sa/seed-cinema-studio).
- Initial revision: `6c1e782a9f30855a8279a12b140237babb6d36b6`.
- Narrated-short sync: merged [PR #31](https://github.com/byteplus-sa/seed-cinema-studio/pull/31)
  at `f7b43ff0db816f098a6c618636b9b0c051295137`.
- Video character-sheet sync: committed Cinema revision
  `e1eeb7424762187f48e8d82470b7aa21f9892413`.
- HyperFrames skills-only consolidation: official v0.10.15, commit
  `d0472870e7be9813b95e80baaecff6f37f725693`; renderer remains 0.8.141.
- Scope: the initial 29 reusable skills, ten generic core skills, three
  narrated-short skills, two local RicksClips capabilities and one video
  character-sheet skill formed 45 capabilities. The approved retirement of
  six HyperFrames entrypoints left 39 installed capabilities. The separate
  Lemo-Opuscar import brought the count to 40. The seven-skill capability
  expansion below brings the current total to 47, with reviewed bundles, retained shared
  contracts/runtime code, and portable regression tests.
- Cinema method: import only explicitly selected bundles from pinned commits.
  The video character-sheet bundle was captured before its source commit;
  all seven captured hashes were verified unchanged at the committed revision.
  The separately approved local RicksClips snapshot is described below.
- Source inventory: [migration manifest](../.agents/catalog/migration.json)
  records each imported destination path, original path and original SHA-256.
  Per-file revisions and prior import history distinguish later synced bundles
  from the initial baseline.
  Superseded files no longer installed are archived in the HyperFrames sync's
  `retired_files`; replaced paths retain `previous_imports` and exact original
  records in `replaced_files`. The prior catalog and lock entries remain in
  `previous_skill_metadata`. The initial Cinema revision, generic-extension
  inventory and earlier syncs remain historical facts.
  These are source hashes, not claims that adapted files remain unchanged.
- Current reviewed bundle hashes: [integrity](../.agents/catalog/integrity.json).

Imports read pinned Cinema source without importing its local changes.
Uncommitted Cinema workflows, its recorded voice assets, local preferences, project media,
credentials, temporary plans and unrelated files are excluded.

## Cinema Capability Expansion

**Seven explicitly selected skills** are imported from Cinema commit
`a16752d0029409de2c0a32f3a21ce5382c011854`: `seedance-lens-presets`,
`seedance-lighting-presets`, `seedance-fight-choreography`, `template-factory`,
`production-localize`, `showcase-html` and `seed-audio-15-prompt`.

- Preserve complete lens, fight and Seed Audio 1.5 prompt bundles unchanged.
  Keep the audio bundle manually maintained, outside automatic sync allowlists,
  with explicit model selection and no generation or media-inspection claim.
- Remove the lighting entrypoint's dispatch to the absent grading specialist.
  Physical light, post grading, source locks and model capabilities stay distinct.
- Adapt Template Factory to the installed destination specialists and contracts.
  Preserve direct-video default, opt-in storyboard planning, source footage,
  canonical references, native Draft gates and audio ownership.
  The missing `seed-genjutsu` transformation package is a reported capability
  gap, not an implicit installation or a reconstructed workflow.
- Localize delivered productions through the existing preservation protocol,
  schema and validator. The absent `microdrama-localize` compatibility skill
  is not imported. Subtitles, re-voice and regeneration retain explicit scopes.
- Install showcase discovery and guidance while reusing the existing
  `.agents/support/showcase-html/` runtime, assets and references. Do not
  duplicate those implementations, replace Studio review, or initialize new
  production canvases. The sync record maps every reused source file and keeps
  its previous import provenance.
- Update current routing, the illustrated planner's remake handoff, aliases,
  catalog, lock and tests without changing production profiles, schemas,
  narration presets or renderers. No other skill additions are included.

The manifest records original source hashes separately from current reviewed
integrity and destination adaptations. No paid model calls, runtime installs,
global skill changes or production-asset migration are part of this expansion.
Cinema's separately authorized skill removals are not an import source.

## Lemo-Opuscar Import

- Source: [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar),
  revision `439b98af08b04400f8fd8a8dd19cd773c0c96532`.
- Import the complete two-file `plugin/skills/lemo-opuscar/` bundle unchanged
  into `.agents/skills/lemo-opuscar/`, with a relative Claude alias.
- Retain the upstream license and applicable MIT/CC BY-NC 4.0 texts separately
  in `.agents/support/lemo-opuscar/`. Record every source path and SHA-256
  in the migration manifest and current bytes in bundle integrity.
- Destination routing is in the [workspace contract](../.agents/contracts/lemo-opuscar.md),
  not a fork of the upstream skill. It preserves opt-in selection, production
  ownership, ignored project storage, dependency approval and audio scope.
- This imports no external runtime, style assets, demos, models or dependencies.
  Upstream bootstrap follows `main`; its later runtime downloads are not pinned
  by this skill import. No setup script or film render ran during installation.
- Commercial film creation and documentation redistribution have different
  terms; see [third-party notices](../THIRD_PARTY_NOTICES.md).

## Initial Import

1. Added project authority and an exact installed-skill routing table.
   Repository scope does not redefine the reusable skills' creative behavior.
2. Retained only the selected skill catalog, lock entries and relative
   `.claude/skills` aliases.
3. Moved shared selection/review implementation from the excluded
   `showcase-html` bundle into `.agents/support/showcase-html`, updating consumers.
4. Moved the shared subtitle engine into `.agents/support/subtitles`, preserving
   the public `subtitle-sidecars` command and its regression behavior.
5. Preserved rule-owner policy references in `.agents/support/policy` without
   installing their original specialist workflows.
6. The initial 29-skill release deferred production orchestration. The generic
   extension below now connects the installed `film-production` capability.
7. Renamed the local Python project and destination update source. Source
   dependency bounds and serialized runtime compatibility boundaries are retained.
   Updated vulnerable transitive packages through the package manager:
   `certifi` to `2026.11.20`, `filelock` to `4.3.3`, `msgpack` to `1.2.4`,
   and `urllib3` to `2.8.0`. The resulting lock passed a vulnerability audit.
8. Added project-scoped HyperFrames execution rules and made excluded-skill
   references explicit pinned source documentation, not local dispatch targets.
   Extended integrity and link validation to shared support resources.

Historical references and optional composition hints do not advertise
uninstalled skills. Source documentation links remain context only. The
destination scope/routing contract takes precedence over upstream dispatch.

## Release Portability Fixes

Hosted Ubuntu runs exposed compatibility issues not caught by the original
macOS working-tree checks:

- Compare imported files' executable status using the owner execute bit.
  Git normalizes executable file modes, so group/other permission bits need
  not match the original local snapshot. Preserve all original snapshot modes
  and hashes as source evidence.
- Require a sheet sidecar's explicit `page` field before selecting its latest
  version. Defaulting a malformed record to page 1 could silently hide a
  later-page record. The regression now corrupts each page deterministically,
  rather than relying on filesystem enumeration order.
- Inspect the mixer's unchanged 24-bit PCM output through FFmpeg/ffprobe in
  media tests. Python's `wave` reader only gained extensible PCM header support
  in [Python 3.12](https://github.com/python/cpython/blob/v3.12.16/Doc/library/wave.rst).
  The Python 3.11-compatible checks retain exact sample counts, channel/rate
  assertions, ducking and cue timing, and additionally verify the PCM codec.
  No mixer behavior or delivered audio format changes.

The scene-board helper's original source hash remains unchanged in migration
provenance; current reviewed bytes are recorded in bundle integrity.

## Generic Core Extension

The same source revision supplies `film-production`, `hyperframes`,
`hyperframes-cli`, `hyperframes-studio`, `seedance-acting-console`,
`seedream-character-sheet`, `seedream-character-outfit`,
`seedream-location-asset`, `setup` and `update`.

- Preserve their names and generic contracts. No `animation-production` fork,
  animation-only design contract, new profile, schema change or stage rewrite.
- Asset/performance entrypoints retain the source content. Repository routing
  and the project brief own availability and creative choices.
- Entry and maintenance guidance resolve installed skills, shipped contracts,
  shared support paths and destination configuration instead of assuming Cinema.
- The updater accepts only the canonical `.claude/support` alias; containment
  protections remain intact and have acceptance/rejection regression tests.
- Existing production profiles and schema bytes remain unchanged. Regression
  tests cover photographic, illustrated and stylized briefs through the same
  generic `film-production` workflow.

## Cinema PR 31 Sync

The approved merged revision adds complete `narrated-animated-short`,
`illustrated-story-short` and `story-short-voice` bundles, including their
references, agent metadata and declarative evaluation cases.

- Sync the generic `seedance-shot-design` camera-path, occlusion and contact
  guidance, plus `editorial-review` candidate playback and two-boundary splice
  checks. Their complete bundles retain source bytes.
- The initial PR #31 import kept the voice bundle unchanged, including the
  approved-speed override and enrollment requirements. Its original source
  hashes remain recorded; the later local voice-preset adaptation is below.
- Retarget the narrated planner's routing link to the destination contract.
  Guard the illustrated planner's unavailable `template-factory` and
  `seedream-character-sheet-cleanup` dispatches without installing them.
- Merge the two HyperFrames format routes into its existing destination
  overlay. Preserve installed-skill checks, pinned runtime and privacy rules.
  Update the project guide, routing, catalog, aliases and README selectively.
- Preserve existing workflow choices, wordless films, intentional holds and
  approved style, words, voice and speed. The new planners hand authorized
  production to `film-production` once; planning alone does not initialize
  projects or call providers.
- Leave runtime profiles, schemas, lifecycle state and generic `seed-tts-3`
  unchanged. This is a capability sync, not an animation-specific fork.

## Cinema Video Character-Sheet Sync

The explicitly selected `seedance-character-sheet` bundle is copied verbatim
from Cinema commit `e1eeb7424762187f48e8d82470b7aa21f9892413`, verified on
remote `main`. Its seven captured file hashes are unchanged from that commit.
The earlier working-tree base is not the bundle's source revision.

- Retain the generic prompt-only leaf, all four references, agent metadata and
  16 declarative evaluation cases. Per-file source hashes are recorded in the
  migration manifest; current bytes are covered by bundle integrity.
- Add only destination discovery, routing, metadata and focused regression
  checks. No broad source-commit cherry-pick or other skill edits are included.
- Keep static identity sheets on `seedream-character-sheet`. Generation,
  uploads, frame extraction, registration and Studio video canon support are
  not added. The optional `seedance-virtual-portrait` handoff is unavailable
  locally; disclose the gap rather than installing it.
- Preserve the independently authored adaptation's source notes and lock
  attribution. No external article media, skill code or license grant is
  imported, and the existing imported-material notices remain applicable.

## Local RicksClips Import

The user separately approved `seed3d`, the complete `ricksclips-video` kit and
merging `roblox-style-voice` into the existing `story-short-voice`.
This produces two new discoverable skills, not three.

- Source: a local, unversioned RicksClips workspace, not a verified Git release.
  Snapshot SHA-256:
  `d9b3e0dacb672a92fc43e765fb6af5aa8a2dda3695ad00809a1771cf1f5b7908`.
- `local_imports` records all 78 source-file fingerprints, source mappings,
  merged skill names and destination adaptations. Source SHA-256 values remain
  distinct from current bundle integrity.
- Copy both complete skill bundles, including the kit's characters, sets,
  renderer, media helpers, references and tests. Exclude caches, credentials,
  production outputs and machine metadata. Preserve the original workspace.
- Align the kit's entrypoint name with its `ricksclips-video` directory, declare
  its orchestration role, and scope its renderer and style recipes to explicit
  selection. Document historical/missing helper limitations rather than
  pretending they are working production commands.
- Keep Seed3D's exact model, payload and curl transport. Adapt output guidance
  to the destination's ignored production workspace. Its GET contract and
  live account/model access remain explicitly unverified.
- Merge Roblox style and its unchanged 38.544-second, 24 kHz mono MP3 into
  `story-short-voice`. General Story, Roblox-style and custom authorized voices
  share one enrollment/synthesis contract. An approved voice or speed always
  overrides a preset; selection does not authorize enrollment or generation.
- Preserve prior Cinema provenance and the generic `seed-tts-3` bundle.
  No runtime production profile, schema or lifecycle enum is changed.
- Resolve and audit the renderer in a disposable sandbox. With explicit user
  approval, override Remotion 4.0.548's `ws` dependency to 8.23.0 for
  [GHSA-37g9-w4hg-h9qr](https://github.com/advisories/GHSA-37g9-w4hg-h9qr).
  The generated lockfile passes npm audit with zero known vulnerabilities.
  Align React development types to the existing React 18/Fiber 8 runtime and
  explicitly include Node/React types, following
  [Fiber 8's compatibility guidance](https://github.com/pmndrs/react-three-fiber/blob/v8.18.0/readme.md).
  No renderer behavior, production geometry or creative gate was changed.
- Publication cleanup removes trailing whitespace and redundant final blank
  lines in three imported renderer files. These formatting-only adaptations
  are declared in the local import record; original source hashes are retained.

On 2026-12-05, the repository maintainer explicitly confirmed permission to
redistribute the copied renderer code and bundled sample and authorized the
public release. This is a recorded maintainer confirmation, not an independently
verified upstream license or permission for new voice enrollment. MIT covers
original contributions only; imported materials and external dependencies
retain their terms. See [licensing and notices](../THIRD_PARTY_NOTICES.md).

## Support Versus Skills

The inherited services preserve request registration, uncertain-submission
recovery, production context, review records, subtitle generation, board
assembly, editorial snapshots and Studio provenance. They are shared support
APIs used by the installed generic capabilities.

Some runtime fields retain Cinema-compatible names, including workflow
identifiers. Keeping these fields does not install an uncataloged skill.
The generic `film-production` name now resolves locally without a schema rename.

## HyperFrames Skills Consolidation

The approved update replaces only `hyperframes`, `hyperframes-cli` and
`hyperframes-registry` from official
[v0.10.15](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.15),
commit `d0472870e7be9813b95e80baaecff6f37f725693`. It retires
`hyperframes-core`, `hyperframes-animation`, `hyperframes-keyframes`,
`hyperframes-creative`, `hyperframes-studio` and `hyperframes-audio`, including
their aliases and active catalog/lock entries.

- Format, motion, runtime, design and Studio guidance now lives under
  `hyperframes/references/`. Update callers rather than leaving retired skills
  as aliases or discoverable compatibility shims.
- Selectively retain the release's mixing guide, carve and audio extraction
  helpers and their local dependencies under `hyperframes`. Source mappings
  identify `skills/media-use/`; that provider skill is **not installed**.
- Preserve generic production ownership, the canonical brief and generated
  unit adapters, manual edits, native audio, privacy, creative freedom,
  approved non-Latin copy and opt-in RicksClips. See
  [workspace policy](../.agents/skills/hyperframes/references/workspace-overlay.md)
  and [destination routing](../.agents/skills/hyperframes/references/animation-workspace.md).
- Catalog `source_revision` is `v0.10.15`; catalog `upstream_hash` and lock
  `computedHash` are hashes of each unmodified upstream `SKILL.md`.
  Per-file source records carry the immutable upstream commit. Current local
  bytes, including overlays, remain separately covered by bundle integrity.
- The retained **renderer stays 0.8.141** and runtime wrappers, schemas,
  production assets and lifecycle values are unchanged. The upstream launcher's
  **0.9.80 security floor stays intact**; do not use it as a path around the
  runtime pin. Check compatibility before using new documented features.
- Preserve Apache-2.0 and bundled font notices at their new paths. Exclude
  upstream monorepo-only tests, provider dependencies and generated caches;
  retain standalone helper tests. Detailed selective-source adaptations are in
  [vendor provenance](../.agents/skills/hyperframes/references/vendor-provenance.md).

This is a skills migration, not runtime qualification. Passing packaging and
helper tests does not establish new renderer capability or creative approval.

## Upstream Materials

The original HyperFrames import recorded
`heygen-com/hyperframes` tag `v0.8.141`, revision
`4a335aa6a1daf7bea766d9bbacc0cb6d43b1ad46`, plus the reviewed Cinema overlays.
Those historical source records remain preserved; the installed skill bundles
now use the v0.10.15 revision above. The lock distinguishes upstream entrypoint
hashes from local bundle integrity.

Preserve notices and licenses included with fonts, scripts and other vendored
assets. This repository does not grant new rights over third-party material.
Verify the applicable terms before redistributing external registry items,
character assets or catalogs. The former `animate-text` adapter and its
external catalog are not part of the consolidated bundle.

## Verification Boundary

Tests and offline validation check packaging, path resolution, metadata,
schemas and local behavior. They do not prove prompt quality, stylized identity
fidelity, actual provider access, native timing control or production readiness.
No model-generated creative assets or paid model qualification are part of this
bootstrap. Local renderer tests use disposable synthetic fixtures.
