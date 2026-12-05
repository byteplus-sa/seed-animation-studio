# Source Migration

## Source

- Repository: [byteplus-sa/seed-cinema-studio](https://github.com/byteplus-sa/seed-cinema-studio).
- Revision: `6c1e782a9f30855a8279a12b140237babb6d36b6`.
- Scope: the agreed 29 reusable skills, complete bundle resources, required
  shared contracts/runtime code, and portable regression tests.
- Method: copy committed Git objects, never the source working tree.
- Source inventory: [migration manifest](../.agents/catalog/migration.json)
  records each imported destination path, original path and original SHA-256.
  These are source hashes, not claims that adapted files remain unchanged.
- Current reviewed bundle hashes: [integrity](../.agents/catalog/integrity.json).

The source repository and its local changes are untouched. Untracked
illustrated-story workflows, local preferences, project media, credentials,
temporary plans and unrelated files are excluded.

## Adaptations

1. Added animation-specific project authority and an exact installed-skill
   routing table. Pure motion graphics do not inherit character-drama gates.
2. Retained only the selected skill catalog, lock entries and relative
   `.claude/skills` aliases.
3. Moved shared selection/review implementation from the excluded
   `showcase-html` bundle into `.agents/support/showcase-html`, updating consumers.
4. Moved the shared subtitle engine into `.agents/support/subtitles`, preserving
   the public `subtitle-sidecars` command and its regression behavior.
5. Preserved rule-owner policy references in `.agents/support/policy` without
   installing their original specialist workflows.
6. Replaced active Cinema production-manager pointers in selected entrypoints
   with caller-owned coordination and explicit missing-capability boundaries.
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

## Support Versus Skills

The inherited services preserve request registration, uncertain-submission
recovery, production context, review records, subtitle generation, board
assembly, editorial snapshots and Studio provenance. They are support APIs,
not a new animation-production orchestrator.

Some runtime fields retain Cinema-compatible names, including workflow
identifiers. Keeping these fields does not install their named skills.
New production orchestration requires a separately reviewed adaptation.

## Upstream Materials

The HyperFrames bundles preserve source provenance for
`heygen-com/hyperframes` tag `v0.8.141`, revision
`4a335aa6a1daf7bea766d9bbacc0cb6d43b1ad46`, plus the reviewed Cinema overlays.
The lock distinguishes upstream entrypoint hashes from local bundle integrity.

Preserve notices and licenses included with fonts, scripts and other vendored
assets. This repository does not grant new rights over third-party material.
Verify the applicable terms before redistributing external registry items,
character assets or catalogs. The bundled `animate-text` adapter's external
catalog licensing caveat remains relevant; that catalog is not installed here.

## Verification Boundary

Tests and offline validation check packaging, path resolution, metadata,
schemas and local behavior. They do not prove prompt quality, stylized identity
fidelity, actual provider access, native timing control or production readiness.
No model-generated creative assets or paid model qualification are part of this
bootstrap. Local renderer tests use disposable synthetic fixtures.
