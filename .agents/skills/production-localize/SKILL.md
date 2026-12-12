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
   For subtitles only, keep the source master and go to step 6.
4. Before spoken generation, verify the exact model, language and operation.
   Use `seedance-prompt-25-dialogue` only for an applicable dialogue prompt.
   Verify re-voice support separately. Keep unsupported languages unresolved
   or agree on an experimental or fallback route. Apply review-mode preflight,
   full review in strict mode and `prepare_request.py --register`. Reconcile
   unknown submissions from `task_ids.json` before retrying and never duplicate a paid operation.
5. For re-voice, keep the approved speaker and picture. With the authorized
   line edits, preserve background stems and patch changed lines only.
   If preservation or support is unresolved, return available
   translations and evidence gaps without substituting a new soundtrack.
   For regeneration, use the installed production owner and unchanged canon.
   Follow the [execution profile](../../contracts/seedance-execution-profiles.md)
   and [promotion contract](../../contracts/draft-promotion.md). For a required native Draft,
   pair `resolution: "480p"` with `draft: true`, inspect and select the Draft,
   then inspect the final separately. Other bindings need verified controls.
6. For requested subtitles, sequence `subtitle-sidecars` with locked target text
   and measured timing from the **delivered version**. Recheck after a retime
   or master change. Its adapter uses `.agents/support/subtitles/`. A subtitle-only
   delivery requires no re-render.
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
