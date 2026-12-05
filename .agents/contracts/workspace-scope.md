# Animation Workspace Scope

## Initial Library

This initial repository contains exactly the 29 skills listed in the
[catalog](../catalog/skills.json) and [README](../../README.md). It supports
independent prompt writing, story development, boards, motion-design domains,
deterministic graphics, subtitles and review.

No production orchestrator is installed. The calling agent owns coordination
under explicit task scope. It may use a selected standalone capability or
the retained support APIs, but must not promise an automatic end-to-end
animation pipeline.

## Deferred Skills

`animation-production`, `film-production`, `micro-drama`, `hyperframes`,
`hyperframes-cli`, `hyperframes-studio`, `motion-graphics`, `general-video`,
character-sheet/outfit/location adaptations, `seedance-acting-console`,
`seed-genjutsu`, `template-factory`, format-specific voice workflows, `setup`
and `update` are not installed as skills in this initial library.

Other names absent from the catalog are also unavailable. Imported references
may retain upstream names as optional composition hints, historical examples,
or source documentation. They do not authorize dispatch, implicit installation
or use of absent helper scripts. Read the destination
[routing table](routing.md) instead. External source links are explanatory
material, not declarations of installed capabilities.

For a request beyond the installed capabilities, report the missing role and
return the supported prompt, specification or handoff. Do not route to a
nonexistent workflow or present a generic prompt as completed production.

## Light Animation Adaptation

Keep the selected medium and animation design invariant. Translate cinematic
terms into observable intent without imposing photographic rendering,
human anatomy, mandatory camera movement or dramatic structure. Character
performance checks apply to character-performance work, not abstract shapes,
title sequences or static assets.

The existing reference and review boundaries remain intact: boards are planning
artifacts, exact text belongs in deterministic graphics, prompting alone does
not establish frame-accurate execution, and playback/listening must support
quality claims.

## Shared Support

The `.agents/scripts/` services and `.agents/contracts/` schemas preserve the
source runtime's request, context, provenance and validation contracts.
They are callable support infrastructure, not extra skills.

- `.agents/support/showcase-html/` retains the selection service, review assets
  and compatibility helpers required by Studio, editorial and delivery APIs.
- `.agents/support/subtitles/` retains the shared subtitle implementation.
- `.agents/support/policy/` retains normative rule-owner references for existing
  request validation without installing their original specialist skills.

Legacy workflow values in runtime metadata remain compatibility values.
An explicit `film-production` value in such a manifest does not install or
select the absent Cinema orchestrator in this repository.

The inherited [production policy](production-policy.md) applies only when the
caller explicitly selects that registered production lifecycle. Standalone
prompt writing remains independent of it.

## Source And Deferred Work

The import uses committed Cinema revision
`6c1e782a9f30855a8279a12b140237babb6d36b6`. No source working-tree changes,
local productions, preferences, credentials or untracked illustrated-story
workflows are included. See [source provenance](../../docs/SOURCE_MIGRATION.md).

Full animation orchestration, an integrated motion-graphics workflow,
animation-specific character/environment authoring, rigging and live model
qualification remain separate work. Do not treat this bootstrap as evidence
that those capabilities or visual quality have been validated.
