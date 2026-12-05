# HyperFrames Runtime Boundary

These are project-vendored skills, not an installed HyperFrames plugin.
Follow [workspace scope](workspace-scope.md) and [routing](routing.md) instead
of upstream plugin, freshness or workflow-installation instructions.

The skills are updated to **v0.10.15**, commit
`d0472870e7be9813b95e80baaecff6f37f725693`, independently of the retained
**0.8.141 renderer**. Read the
[workspace overlay](../skills/hyperframes/references/workspace-overlay.md)
and [Animation routing](../skills/hyperframes/references/animation-workspace.md).
Documentation of newer commands, attributes, effects or fonts is not proof
that the pinned runtime supports them.

## Local Runtime

The retained Studio wrapper pins HyperFrames `0.8.141`. Use its project-scoped
forwarding API when a registered Studio project was explicitly selected:

```bash
uv run python .agents/scripts/studio_project.py hf projects/<slug> check --json
```

For a selected manifest-backed unit, put `--unit ID` before the project.
An existing composition does not authorize creating a second project or
overwriting its package files. Resolve runtime incompatibilities explicitly.
CLI invocations can download their pinned package if absent; obtain scope
before installing tools or fetching runtime packages.

The wrapper supplies:

```text
HYPERFRAMES_SKIP_SKILLS=1
HYPERFRAMES_NO_UPDATE_CHECK=1
HYPERFRAMES_NO_TELEMETRY=1
DO_NOT_TRACK=1
```

Preserve those controls for any explicitly selected alternative local command.
Verify helper and project dependencies before execution; registry downloads,
fonts and third-party runtimes require their own availability and license checks.

The upstream `plugin-cli.mjs` launcher retains its `0.9.80` security floor.
Do not lower it, invoke it to bypass the retained pin, or silently select
`latest`. Use the existing Studio wrapper. New helper and feature support
requires an authorized help check and a disposable fixture on the actual
pinned runtime; stop at a capability gap instead of upgrading automatically.
The old renderer does not inherit the new received-project protections.
Do not execute unreviewed received compositions on it.

## Installed And Unavailable Workflows

Only `hyperframes`, `hyperframes-cli` and `hyperframes-registry` are installed
as HyperFrames skills. Format, motion, look, runtimes, Studio conventions and
selective audio helpers are consolidated inside `hyperframes`.
`film-production` owns selected registered production.
`general-video`, `motion-graphics`, `media-use` and other uncataloged upstream
workflows are not installed. Documentation may name them as upstream context;
never treat that as an installed dispatch target.

The [mixing guide](../skills/hyperframes/references/mixing.md) and
`hyperframes/audio/scripts/` retain scoped local audio work without installing
the upstream media provider skill. Native audio remains sufficient unchanged;
finalization does not authorize processing. Preserve source masters, preview
edits with `--dry-run`, and verify actual playback after any authorized change.

Do not run `hyperframes skills update`, `skills check`, `npx skills add`,
global skill installers or plugin updates to resolve a missing capability.
Do not invoke missing workflow helpers. Report the gap and return the
supported design, composition or handoff.

External publishing, feedback, cloud rendering, account operations and tool
upgrades require explicit scope. Do not emit telemetry or alter global
configuration as a side effect of local composition work.
