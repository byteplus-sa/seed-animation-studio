# Seed Animation Studio Agent Contract

This repository contains 29 reusable capabilities for AI animated shorts and
deterministic motion graphics. It is an initial skill library, not a complete
animation-production orchestrator or an editable character-rigging pipeline.

## Authority And Scope

Read [workspace scope](contracts/workspace-scope.md), then
[routing](contracts/routing.md). These destination contracts override source
workspace dispatch instructions in imported skills and references. Preserve
current user instructions, selected models, assets, scripts and creative locks.

The installed catalog is authoritative. An upstream skill mentioned in prose
or linked as source documentation is not installed. Never install missing
HyperFrames workflows globally, reconstruct their execution from memory, or
claim an unavailable skill ran. State the capability gap and return the usable
prompt, design, asset specification or scoped operation already supported.

Canonical skills live only in `.agents/skills/`. `.claude/skills/` contains
relative aliases, not copies. `.agents/support/` contains shared implementation
and policy references, not additional discoverable skills. Do not modify
global skills, another repository, or Cinema's working tree.

## Animation Direction

- Keep generated animated shorts and deterministic motion graphics separate
  unless the brief explicitly combines them.
- Preserve the requested medium, shape language, anatomy, proportions,
  silhouettes, palette and movement style. Do not impose photorealistic skin,
  five-finger anatomy, live-action optics or human facial mechanics on a
  stylized or nonhuman design.
- Character objectives and continuity matter when characters are present.
  Abstract motion graphics do not acquire dramatic-scene or acting gates.
- Preserve quiet holds, wordless scenes and intentional static framing.
  Animation is not permission to add movement or extra generated clips.
- Storyboards, panel crops, board sheets and animatics are planning artifacts,
  not Seedance references under the retained reference contract.
- Use deterministic graphics for exact text, logos and layouts. Generated
  imagery does not establish editable vector geometry or layered artwork.
- Prompt timing is approximate. Exact typography timing, frame boundaries
  and authorized audio alignment require deterministic execution and review.

## Capability Boundaries

Each leaf handles one capability and returns its result to the caller. Prose
composition hints do not authorize leaf-to-leaf invocation. `prompt-review`
is an explicitly classified review orchestrator, not a production manager.
No production orchestrator is installed.

Use only available tools for explicitly authorized execution. Prompt-only
requests remain writing-only and require no credentials, production project,
paid probe or generation approval ceremony. Before any generation, verify the
exact current model, operation, transport, reference roles and native draft
controls. Preserve explicit model pins and never silently downgrade them.

The imported policy's preferred models are Seedream 5.5
(`dola-seedream-5-5-261028`) and regular Seedance 2.5
(`dreamina-seedance-2-5-260628`). These identifiers are selection preferences,
not proof of current availability or account access. The calling environment
owns generation integrations; this repository installs no MCP connection.

For explicitly selected production tooling, follow
[generation access](contracts/generation-access.md),
[production policy](contracts/production-policy.md),
[execution profiles](contracts/seedance-execution-profiles.md) and the required
request/review/registry contracts. Persist operations before submission,
recover uncertain submissions without duplication, and never fabricate
inspection, listening, selection or approval.

Preserve native or supplied audio unchanged unless audio editing is explicitly
requested. Finalization alone does not authorize mixing, normalization,
muting, padding, re-voicing or word surgery. Rendering is not publishing.

## Runtime And Privacy

Use the inherited tested HyperFrames version `0.8.141` when invoking the
support wrapper. Retain `HYPERFRAMES_SKIP_SKILLS=1`,
`HYPERFRAMES_NO_UPDATE_CHECK=1`, `HYPERFRAMES_NO_TELEMETRY=1` and
`DO_NOT_TRACK=1`. External publishing, feedback, cloud jobs, upgrades and
account operations require explicit scope.

Existing runtime manifests may retain Cinema-compatible field names and
workflow values. Those are serialized compatibility values, not installed
skill dispatch targets. Do not rename schemas or reinterpret existing hashes
as part of a cosmetic repository rename.

Credentials come from runtime configuration. Never commit `.env`, tokens,
signed URLs, generated production assets or local preferences. Confine
external paths, preserve source files and use argument arrays for subprocesses.

## Maintenance

Preserve the source revision and file hashes in `catalog/migration.json`.
Do not blindly sync from Cinema or overwrite animation overlays. Import new
skills only with explicit scope and a reviewed catalog classification.
Keep skill names, lock entries, README rows, aliases and bundle integrity
consistent. Run `.agents/scripts/sync_catalog.py --refresh-integrity` in
check mode before writing reviewed catalog changes.

The reusable runtime and schemas have regression tests. Use the commands in
the README, including the offline validator. An unavailable browser, provider
or renderer is an unverified test, not a pass. Local or provider success is
not evidence of visual quality. Do not commit or push without authorization.
