# Getting Started

**Start with prompts, then enable only the execution path you need.** This is
a skill repository, not a hosted application. Opening it does not configure
accounts, enroll voices, submit model jobs or grant generation authorization.

## Fresh Checkout

Clone `https://github.com/byteplus-sa/seed-animation-studio.git` with your Git
client and open that checkout as the agent's workspace. Run the commands below
from its root unless another working directory is stated.

| Path | Prerequisites |
| --- | --- |
| Read skills and write prompts | An agent that can read local Markdown |
| Preference helper | Python 3.11+ on macOS or Linux |
| Shared tools and tests | Python 3.11+, uv, Git; Node 24 for launcher tests |
| Local media processing | FFmpeg and ffprobe; jq for the Seed3D helper |
| HyperFrames composition | Node 24, compatible Chrome/Chromium, the pinned runtime |
| RicksClips renderer | Node 24/npm, compatible Chrome/Chromium, its locked packages |
| Provider generation | Explicit scope, available integration, authorized account and model access |

CI checks Python 3.11 and 3.14. Windows users should use a compatible Linux
environment for the hardened preference helper and shell tools. Native Windows
preference writes require the documented fallback and do not inherit the
helper's filesystem guarantees.

Install prerequisites through your approved tooling. Once installation is
authorized, restore the Python environment without updating its lock:

```bash
uv sync --locked
uv run --no-sync python -B .agents/scripts/validate_workspace.py --offline
uv run --no-sync python -B .agents/scripts/sync_catalog.py --refresh-integrity
```

**Expected:** validation reports 39 skills and no findings; catalog check
reports `"changed": []`. The default validator checks tracked files. For
uncommitted additions, follow the prospective-inventory guidance in the
[agent contract](../.agents/AGENTS.md#verification), not a premature commit.

## Skill Discovery

Read [AGENTS.md](../AGENTS.md) and its canonical guide first.

- Canonical skills are under `.agents/skills/<name>/SKILL.md`.
- `.claude/skills/` contains relative discovery aliases, not independent copies.
- Slash-command support depends on the host. If `/setup` is not recognized,
  say "Read `.agents/skills/setup/SKILL.md` and run setup."
- Do not globally install these skills, follow every inherited optional route,
  or assume every upstream capability is present. Use the
  [installed routing table](../.agents/contracts/routing.md).

## Run Setup

**Setup saves preferences; it does not install runtimes or start production.**
Inspect current choices without writing:

```bash
python3 -B .agents/scripts/workspace_preferences.py show
```

On a fresh checkout, `"configured": false` is expected. Ask the agent to run
`/setup` or "run setup" and choose the workspace or an explicitly named
production. Choose **Prompts only** (recommended first), **End to end** for
agent selection, or **Review each step** for your approval before each
dependent stage. Set review depth separately. One-off overrides stay in chat.

The agent shows the proposed values before saving. Preferences live under
ignored `.agents/local/`, with production overrides under
`.agents/local/projects/<project>/`. Do not put credentials or voice IDs into
shared preferences. Never copy another machine's preference files into Git.

## Choose A Route

| Request | Entry |
| --- | --- |
| Narration-first animation across visual styles | `narrated-animated-short` |
| Explicit editorial-illustration story | `illustrated-story-short` |
| General registered production | `film-production` |
| HyperFrames composition or existing Studio work | `hyperframes` |
| Explicit procedural RicksClips-style toon kit | `ricksclips-video` |
| Standalone narration or voice choice | `story-short-voice` |
| Seed3D image-to-3D asset | `seed3d` |

For a credential-free first exercise, ask:

> Use narrated-animated-short to plan a fictional 15-second watercolor short.
> Prompts only. Keep a landscape frame and a quiet, static final shot.

The result should be a planning handoff with provisional timing, not provider
calls, credential requests or a fabricated production record.

## Select A Voice

Use the single `story-short-voice` skill. Choose General Story, Roblox-style
or a custom authorized voice. Delivery style and voice identity are separate:

- General Story suggests 1.12x only when pace is open.
- Explicit Roblox-style selection suggests 1.05x only when pace is open.
- Custom voices use the requested or approved settings.
- Approved voice, words and speed override every preset.

The bundled MP3 is not a voice ID and does not authorize enrollment. Confirm
permission and enrollment scope before uploading a recording. Text-only and
tags-only work requires no account access. See
[voice selection](../.agents/skills/story-short-voice/references/voice-presets.md).

## HyperFrames Or RicksClips

**Keep the selected renderer and existing project ownership.** Do not convert
between them or migrate an active Studio project without explicit scope.

HyperFrames uses the retained `0.8.141` runtime and privacy controls in the
[runtime contract](../.agents/contracts/hyperframes-runtime.md). Start from
`hyperframes`; preserve existing Studio files and use the documented wrapper.

For the RicksClips kit, choose a new ignored production directory first. The
following example refuses to overwrite an existing workspace:

```bash
mkdir -p projects
test ! -e projects/my-toon-short && cp -R .agents/skills/ricksclips-video/code projects/my-toon-short
```

Run the next commands **from `projects/my-toon-short/`**, never the canonical
skill directory:

```bash
npm audit --package-lock-only
npm ci --ignore-scripts
./node_modules/.bin/tsc --project src/videos/01_example/tsconfig.json --noEmit
npm run gates
./node_modules/.bin/remotion bundle src/index.ts --out-dir out/bundle
```

Stop if audit or gates fail. With local rendering authorized, `npm run still`
renders one example frame and `npm run preview` renders the example clip.
The example has no narration. Browser installation, new production assets and
audio processing require their own scope. See the
[kit runtime guide](../.agents/skills/ricksclips-video/code/CODE_README.md)
for Lite/Full choices and legacy-helper limitations.

## Seed3D And Credentials

This dry run needs Bash and jq, but no credentials or network:

```bash
bash .agents/skills/seed3d/scripts/seed3d.sh submit https://example.invalid/front.png --dry-run
```

For separately authorized real execution, use an exported `ARK_API_KEY` or
the ignored root `.env`. [.env.example](../.env.example) contains only the
variable name; do not overwrite an existing `.env` or paste keys into chat.
The helper's exact model and request remain pinned. Its live retrieval
compatibility is not established by offline tests. Read the
[Seed3D skill](../.agents/skills/seed3d/SKILL.md) before any submission.

## Verification And Limits

Run the [README verification commands](../README.md#verification) before
contributing changes. CI runs catalog checks, Python suites, lint, type checks,
dependency audits, launcher tests and a disposable renderer smoke test.
It uses no provider credentials and makes no paid generation requests.

`STUDIO_SMOKE` and `PORTABILITY_FONT` remain opt-in checks with additional
prerequisites. Report skips explicitly. The imported historical alignment and
stills helpers are not the validated default render path. A successful build
or technical test does not prove live model access, temporal quality,
pronunciation, likeness or creative approval.

Keep production assets in ignored `projects/`, preserve source media and
existing work, and review [licensing and notices](../THIRD_PARTY_NOTICES.md)
before redistributing imported materials.
