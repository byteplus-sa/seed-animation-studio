---
name: production-localize
description: Orchestrator for localizing delivered films, shorts and episodes with preserved sources. Use for new language or market versions. Do not use for first production or isolated subtitle files.
---

# Production Localize

This is an explicit orchestrator. Sequence only the specialists needed for
the chosen route; the leaves never invoke each other. Follow the shared
[localization protocol](../../contracts/production-localization.md) and
[production policy](../../contracts/production-policy.md).
Apply [generation access](../../contracts/generation-access.md) before provider
work; prompt-only translation or planning does not initialize Studio, upload,
register or generate media. Preserve explicit model pins and verify current
model, operation, transport and language capabilities.

Use [destination routing](../../contracts/routing.md). `microdrama-localize` is
not installed; do not dispatch to it or reconstruct its workflow. Localize
supplied micro-drama through this generic protocol while retaining its existing
creative intent. Keep `film-production` as the registered production owner.

## Scope and Preservation

Require the delivered source master, locked source lines, canonical references,
selected unit, target language/register and stated use limits. Keep scripts,
source-language lines, canon and all earlier renders intact. Inventory their
paths and hashes before work. Source picture and timing stay unchanged for
subtitles/re-voice; regenerate is an explicitly chosen new version with new
reviews. Preserve narrative beats, quiet passages and the ending actually
supplied, never impose micro-drama structure on a film.
For wordless work, never invent dialogue or a speech/subtitle gate. Preserve
native and supplied audio except for the explicitly authorized localization
delta; finalization alone does not permit normalization, muting or retiming.

## Sequence

1. Record scope and the source inventory. Inventory the actual edit and line
   windows. Resolve target language, variety, register, glossary and reviewer
   availability without assuming a market.
2. Draft a line-by-line translation sheet that retains source text, speaker,
   addressee and relationship register. Record proposed alternatives separately.
   Obtain required text acceptance before generation or delivery. Keep cultural
   claims `unverified` without native-speaker evidence.
3. Choose subtitles only, line-scoped re-voice with preserved soundtrack, or
   full regenerate. Explain what picture/audio changes, available cost estimates and
   lip-sync limitations. Never silently upgrade into a paid route.
4. For spoken target audio, verify the selected model and operation before
   the language check. Use `seedance-prompt-25-dialogue` where applicable.
   Use the actual audio tool's verified language
   capability for re-voice. Unlisted languages require a recorded experimental
   or fallback route, never a promise of native speech.
5. Sequence `subtitle-sidecars` with locked target text and measured timing.
   Its existing adapter uses `.agents/support/subtitles/`; no micro-drama
   subtitle skill is required. Subtitle-only delivery does not re-render the
   unchanged master.
   For re-voice, sequence audio prompt/tool work only with verified capabilities
   for the selected voice, preserve background stems and patch changed lines only.
   If soundtrack preservation or language support is unavailable, leave the
   spoken route unresolved and return the translation, available sidecars and
   capability gaps; never silently change routes or replace the soundtrack.
   For regenerate, sequence the existing installed video workflow with unchanged canon
   under the [execution profile](../../contracts/seedance-execution-profiles.md).
   Exact standard 2.5 and Premium require `resolution: "480p"` and `draft: true`,
   reviewed selection and the [promotion contract](../../contracts/draft-promotion.md).
   Other exact bindings need verified preview mechanics. Inspect final takes
   separately; a lower resolution alone does not establish native Draft.
6. Before any generation, apply the review-mode preflight (full review in strict mode) and durable
   `prepare_request.py --register`. Reconcile unknown submissions from
   `task_ids.json`; never duplicate a paid operation or switch transports
   as a retry. Preserve current authorization and creative scope.
7. Inspect the localized output under the shared QA protocol: locked-line
   transcript comparison, listening where audible, full-cut picture/timing,
   soundtrack preservation, subtitle/player checks and honest lip-sync verdict.
   A still or transcript never establishes listening or temporal evidence.
8. Return a new versioned output set, translation sheet, QA findings and
   source-preservation record. The caller's supported Studio lifecycle owns
   rendering and mode-valid locks; this route does not add runtime edit import.

## Validation and Handoff

```bash
uv run --no-sync python .agents/scripts/production_post.py localization projects/<slug> \
  --record localization/<unit>/<language>/record-v01.json --unit <unit>
```

Use the existing [localization schema](../../contracts/schemas/localization.schema.json)
and `production_post.py` validator; add no alternate runtime or schema fields.
The record validator is read-only. It checks current source/output hashes and
aliasing, not speech quality, identity, stream equality or approval authority.
Do not label a valid record a delivered or creatively approved production.
Missing playback, listening or cultural evidence remains unresolved. Preserve
the source inventory and versioned outputs for the caller's supported delivery
and review lifecycle.
