# HyperFrames Runtime Boundary

These are project-vendored skills, not an installed HyperFrames plugin.
Follow [workspace scope](workspace-scope.md) and [routing](routing.md) instead
of upstream plugin, freshness or workflow-installation instructions.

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
For compatible bundled Node helpers, bind
`HYPERFRAMES_SKILL_PKG_VERSION=0.8.141` rather than silently selecting latest.
Verify helper and project dependencies before execution; registry downloads,
fonts and third-party runtimes require their own availability and license checks.

## Installed And Unavailable Workflows

`hyperframes`, `hyperframes-cli` and `hyperframes-studio` are installed with the
domain skills. `film-production` owns selected registered production.
`general-video`, `motion-graphics`, `media-use` and other uncataloged upstream
workflows are not installed. Documentation may name them as upstream context;
never treat that as an installed dispatch target.

Do not run `hyperframes skills update`, `skills check`, `npx skills add`,
global skill installers or plugin updates to resolve a missing capability.
Do not invoke missing workflow helpers. Report the gap and return the
supported design, composition or handoff.

External publishing, feedback, cloud rendering, account operations and tool
upgrades require explicit scope. Do not emit telemetry or alter global
configuration as a side effect of local composition work.
