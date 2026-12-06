---
name: showcase-html
description: Build local HTML galleries and maintain legacy canvases. Use for asset comparisons, before/after views or existing showcase.json reviews. Not for new production setup or Lark documents.
---

# Showcase HTML

## Scope

**New registered productions use Studio**, through
[studio_project.py](../../scripts/studio_project.py) and the
[production policy](../../contracts/production-policy.md).
Do not create a production `showcase.json` for a new or Studio project.
Do not use `--serve` for Studio, initialize a second lifecycle, migrate a legacy
project unasked, or claim a comparison page records approval.

Use quick mode for ad-hoc files or optional Studio comparisons. It is
**never a Studio stage gate**. Use persistent canvas mode only for an existing
pre-Studio project with `showcase.json`. A standalone manifest-driven gallery
may use the non-canvas schema in its own review directory; do not place that
manifest at a Studio production root or substitute it for production state.

This is a discovery and authoring skill, not a second runtime. All scripts,
assets, templates and schema references live in
[shared support](../../support/showcase-html/references/schema.md).
Do not copy them into this skill, add wrappers, or invoke sibling skills.
Return composition or fallback-review needs to the caller. No provider calls,
dependency installation, audio processing or publishing are implied.

Run commands from the repository root with the existing environment.
It supplies `ruamel.yaml` and `jsonschema`; report missing dependencies instead
of installing them. FFprobe adds metadata; FFmpeg is needed only for requested
contact sheets, portfolio thumbnails or showreels.

## Quick Gallery

Confirm the input files and the intended project or selected unit. Validate
every path as an existing supported media file before running: the shared CLI
warns and skips missing paths when other inputs exist. Do not present a partial
gallery as a complete comparison.

```bash
uv run --no-sync python .agents/support/showcase-html/scripts/generate_showcase.py \
  --quick projects/example/media/take-01.mp4 projects/example/media/take-02.mp4 \
  --out projects/example/review/comparison.html --open
```

The same command accepts mixed images, audio and video. Videos in one directory
are grouped as takes; images and audio get separate grids. Quick mode writes
HTML plus same-stem CSS: **no script, no server**, no manifest, no selection
state and no lock. It opens a browser only with `--open`.

Always specify `--out` under the chosen project's or unit's `review/` directory,
never the production root. Without it the CLI writes `_quick_review.html` and
`_quick_review.css` in the current directory. Links are relative to the page;
keep the CSS and media available on the same disk for `file://` playback.
The CSS comes from the same shared `assets/review-page.css` used by Studio's
`sync-elements`; do not fork its theme.

Add `--contact-sheets` only when requested. It writes four-frame JPEG strips
beside the source videos. Quick pages do not provide synchronized JavaScript
playback or pick-winner controls. Inspect every displayed input, playback and
sound as appropriate; successful HTML generation is not creative approval.

## Existing Legacy Canvas

Read the [schema](../../support/showcase-html/references/schema.md) before
authoring sections and the
[canvas contract](../../support/showcase-html/references/production-canvas.md)
before lifecycle or selection work. Their references to "production" and
"project initialization" apply **only to the legacy canvas path**, not Studio.
`--init` is legacy-only: use it solely for explicitly authorized reconstruction
of a known pre-Studio canvas after `project.md` exists. Prefer restoring its
original manifest and evidence. It refuses to overwrite an existing manifest;
it is never the initializer for a new registered production.

Edit the existing manifest, not generated HTML or the shared template.
Inventory `elements/**`, `scenes/**` and immutable `prompt_*.md` snapshots.
Populate `refs` from each shot's exact ordered `references:` bindings; retain
reference paths so their hashes participate in freshness checks.

| Section | Authoring contract |
| --- | --- |
| `grid` | Color-coded element, video or audio cards with media, exact `promptFile`, reference paths and optional review/selection fields |
| `takes` | `groups[].takes[].media` objects with `type: "video"` and `src`; never flat cards or string media paths |
| `table` | Before/after rows with prompt/input and result media |
| `panel` | One full-width combined-view media file and caption; composing that media is separate, explicitly scoped work |

For a reference pin, put the pin and generated takes in the same
`shot-generation` group so both play together. Leave pin entries comparison-only.
Selectable variants share `id` and `manifest`; use `selected_variant`, or
`selected_variants` with `key`. Takes also need `filename` matching the media
basename. Version 1 canvas selections need passing `reviewPath` evidence.
Use `promptFile` verbatim rather than retyping prompts.

```bash
uv run --no-sync python .agents/support/showcase-html/scripts/generate_showcase.py \
  projects/<legacy-project> --stage <stage-id> --open
uv run --no-sync python .agents/support/showcase-html/scripts/generate_showcase.py \
  projects/<legacy-project> --check --stage <stage-id>
```

The persistent HTML embeds data, source text, CSS and renderer, not media bytes.
Keep referenced media beside it at the declared project-relative paths.
It has no build step or external CSS/JS dependency. Standard video nodes create
native players on **Play video**; playback failures remain visible through
`data-playback-error`. Takes support synchronized playback and prompt toggles.
FFprobe fills chips; `--contact-sheets` also saves enrichment to the manifest.

Keep all eight stages ordered and every section stage-tagged. After each
material change, regenerate and inspect the page in either approval mode.
`--check --stage` binds current stage, approval mode, manifest, sources, template
and renderer hashes. Stale or incomplete evidence keeps a legacy stage open.
`--check` is read-only even with `--contact-sheets`; it is not a media decode or
quality audit. Non-canvas galleries may omit `--stage`.

## Legacy Selection And Locks

Disk-opened persistent HTML is read-only. To persist user choices for an
existing legacy canvas, use the localhost server:

```bash
uv run --no-sync python .agents/support/showcase-html/scripts/generate_showcase.py \
  projects/<legacy-project> --stage <stage-id> --serve --port 8000
```

Save writes selected manifest fields, `selection.json` and the UTC JSONL
`selection.log`. Browser and CLI use the same validated selection service.
For `approve_for_me`, supply hash-bound passing reviews and decision envelopes:

```bash
uv run --no-sync python .agents/support/showcase-html/scripts/generate_showcase.py \
  projects/<legacy-project> --stage <stage-id> \
  --apply projects/<legacy-project>/decisions/selection-envelope.json \
  --expected-revision <revision>
uv run --no-sync python .agents/support/showcase-html/scripts/generate_showcase.py \
  projects/<legacy-project> --stage <stage-id> \
  --stage-decision projects/<legacy-project>/decisions/stage-decision.json \
  --expected-revision <revision>
```

In `ask_for_approval`, recommend rather than approve. Register reviewed stage
`lockCandidates`; the user inspects and approves through the server, which
records its own authorization event. `--stage-decision` cannot claim user
authorization. Explicit `--set-approval-mode` changes affect future decisions
and refresh HTML. Never invent decision, review, playback or listening evidence.

Use the shared stage helper for `review`, `lock`, `advance` and `reopen`:

```bash
uv run --no-sync python .agents/support/showcase-html/scripts/stage_lock.py --help
uv run --no-sync python .agents/support/showcase-html/scripts/stage_lock.py review --help
```

`review` scaffolds evidence with artifact, method, coverage, checks, observations
and recommendation. Video needs temporal/playback evidence; audio needs
listening. `lock` records an agent lock or registers a user candidate according
to approval mode. `advance` requires a passing canvas check and `--source` if
the next stage lacks evidence. `reopen --stage ... --reason ...` preserves
superseded locks and resets later stages instead of erasing history.
Picture and final-master locks remain required at their legacy checkpoints;
separate audio work is optional and native/supplied sound remains unchanged.

All selections validate before writing, including registered variants, review
hashes, supported fields, path containment and YAML structure. YAML edits retain
unrelated fields, comments and body; duplicate keys and anchors/aliases fail.
The server binds `127.0.0.1`, requires a same-origin session token and bounded
JSON writes, and serves media with single byte ranges. Stale revisions return
409: reload rather than overwrite. Restart after changing the manifest.

Writer locks and `.selection-journal.json` coordinate/recover batches. Preserve
a conflicting journal and later user edits; never delete recovery state to force
a save. Resolve failed HTML refresh separately from an already applied decision.
The manifest is not merge-safe: read fresh, coordinate writers and apply minimal
atomic edits, never overwrite a stale copy.

## Legacy Portfolio

```bash
uv run --no-sync python .agents/support/showcase-html/scripts/portfolio.py \
  projects/portfolio projects/<legacy-project> --title "Selected projects"
```

The helper reads legacy final-master locks, checks artifact hashes and emits
canvas links and subtitle tracks. It is not a Studio delivery adapter.
`--showreel` stream-copies compatible locked masters and writes a build record.
Incompatible layouts require separately authorized conforming; do not add
silence, gain matching, limiting or audio re-encoding.

On delivery-stage SRT sources, set confirmed `language` and optional nonblank
`label`, for example `{"path":"assembly/master.srt","kind":"data","language":"es"}`.
Every SRT beginning with the locked master's stem is selected in lexical path
order. Explicit language wins; otherwise a suffix such as `.pt-BR.srt` is used.
Tags require two or three ASCII letters, then optional hyphen-separated subtags
of two to eight ASCII letters/digits; this checks syntax, not a language registry.
Missing, null, malformed or `und` language fails before rendering with JSON on
stderr and exit 1. Never infer language from locale, operator or market packs.
Labels are escaped; absent labels use the known language name or tag. Tracks
are `<project-slug>.<language>.vtt` with `srclang`. No selected SRT means no
language metadata requirement.

## Verification

Run the installed integration tests from the repository root:

```bash
uv run --no-sync python -B -m unittest discover -s tests -p 'test_showcase*.py' -v
```

These exercise shared-runtime discovery, temporary synthetic quick galleries,
relative media/CSS paths, invalid inputs and no production manifest/state writes.
The video fixture uses existing FFmpeg/ffprobe or reports a skip. They do not
claim browser playback, server approval or creative quality validation.
For actual review, open the page and inspect its requested media; an OS-player
fallback cannot satisfy a legacy canvas checkpoint or a Studio stage gate.
