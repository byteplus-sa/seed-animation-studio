# Licensing And Imported Materials

**The [MIT license](LICENSE) covers original contributions only where their
authors can grant those rights.** It does not replace imported materials'
terms, voice permissions, trademarks, font licenses or external service terms.
Do not infer a blanket downstream license from this repository being public.

## Provenance

| Material | Source And Treatment |
| --- | --- |
| Lemo-Opuscar skill and bootstrap | Lemo-Opuscar by Lemomo (LemoLab), from [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) at `439b98af08b04400f8fd8a8dd19cd773c0c96532`. The two skill files are unchanged. Markdown is [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/); setup code is MIT. Preserve the [upstream license](.agents/support/lemo-opuscar/LICENSE), [CC BY-NC text](.agents/support/lemo-opuscar/LICENSES/CC-BY-NC-4.0.txt) and [MIT text](.agents/support/lemo-opuscar/LICENSES/MIT.txt). Local routing is separate original guidance. Commercial/client film creation is covered by upstream's additional permission; commercial redistribution or product/service embedding of the docs requires separate permission. The external runtime, style library and media are not bundled. |
| Cinema-derived skills, shared runtime, contracts and tests | Imported from the revisions identified in [source migration](docs/SOURCE_MIGRATION.md). Preserve their existing notices and the per-file history in the [migration manifest](.agents/catalog/migration.json). |
| HyperFrames skill bundles and helpers | The catalog records upstream `heygen-com/hyperframes` v0.10.15 with local overlays and selective audio helpers, separately from the retained 0.8.141 renderer. Preserve the bundled [Apache-2.0 license](.agents/skills/hyperframes/LICENSE), upstream attribution and applicable terms; repository MIT does not independently relicense this material. |
| FFmpeg skill guidance | The [skill lock](skills-lock.json) records `digitalsamba/claude-code-video-toolkit` provenance and its original hash. An upstream commit was not recorded; do not invent one. |
| RicksClips renderer and examples | Imported from the explicitly identified local snapshot, not a verified public Git release. On 2026-12-05 the repository maintainer explicitly confirmed permission to redistribute the copied renderer source. This records that confirmation, not an independently verified upstream license or a new blanket MIT grant. |
| Roblox-style voice reference | The maintainer also confirmed permission to redistribute the unchanged bundled MP3 on 2026-12-05. This does not authorize a new enrollment, cloned-voice use or impersonation. Each use must have the necessary permission and account authorization. |
| External dependencies and registry assets | npm/Python dependencies, Remotion, Three.js, fonts, models and downloaded registry components retain their own terms. Lockfiles and vulnerability audits do not establish licensing rights. |

## Bundled Fonts

Keep these license files with any redistributed copies of their fonts:

- [Inter license](.agents/skills/hyperframes/assets/frame-presets/code-editorial/fonts/OFL-inter.txt)
- [EB Garamond license](.agents/skills/hyperframes/assets/frame-presets/code-editorial/fonts/OFL-eb-garamond.txt)
- [JetBrains Mono license](.agents/skills/hyperframes/assets/frame-presets/code-editorial/fonts/OFL-jetbrains-mono.txt)

The former `animate-text` adapter and its external catalog are not bundled in
the consolidated skills. Any separately acquired catalog retains its own terms.

## Style References And Media

RicksClips, Roblox and other named styles are descriptive inspiration or
workflow labels, not claims of affiliation, sponsorship or ownership. Create
original stories and artwork; do not treat a style reference as permission to
copy a source video, character, script, recording or protected brand asset.

User production outputs and private source media belong in ignored
`projects/`, not the reusable skill library. Keep credentials, account-specific
voice IDs, signed URLs and local preferences out of Git.

Where an imported component has no explicit license in this checkout, consult
its owner or authoritative source before downstream reuse. A maintainer's
redistribution confirmation does not resolve every user's intended use.
