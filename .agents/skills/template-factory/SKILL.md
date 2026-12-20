---
name: template-factory
description: Orchestrator for reference-led video adaptations and remakes. Use direct video reference by default, or storyboard mode on explicit request. Unavailable specialized transformations return a handoff.
---

# Template Factory

Work from one source video and the user's requested changes. Default to
**direct video reference**. Choose **storyboard mode** only when the user
explicitly asks for a storyboard. Keep the selected production unit, supplied
script, and confirmed creative choices. Follow
[generation access](../../contracts/generation-access.md) to select the route.
Use Lumina for an explicitly requested standalone Lumina run. For Studio work,
follow the [production policy](../../contracts/production-policy.md).
For prompt-only work, inspect locally and return the requested storyboard plan
or generation prompt with proposed ordered references and settings.
Prompt-only means no extraction, upload, generation or registration; missing
source evidence remains unresolved, not permission to acquire or create assets.

## Installed Capability Boundary

Read [destination routing](../../contracts/routing.md) before dispatch.
`seed-genjutsu` is not installed. Specialized character swaps, restyle and
motion transfer that require it cannot execute here. Do not install it or
reconstruct its two-stage scene recipe from source links or retained policy
references. Explicit scene-image off does not supply the missing specialist.
Return a bounded handoff with the source inventory, requested changes,
preservation locks, available reference roles and unresolved requirements.
A generic `seedance-prompt` draft may express the intent, but is not a
substitute for the unavailable transformation or permission to execute it.
An explicitly requested storyboard-only plan remains available.

This orchestrator sequences installed specialists; prompt leaves return their
packages without invoking each other. Keep `film-production` as the owner of an
existing registered lifecycle; do not initialize another production or add a
workflow value. The sequence below covers supported generic adaptations only.

## Sequence

1. **Inspect the source and define the change.** Obtain a decodable copy and
   record its source, hash, duration, frame rate, resolution, aspect ratio,
   audio streams, and relevant cuts. Inspect timestamped frames with native
   multimodal perception, using adjacent frames or direct playback to clarify
   motion. Record what the user wants changed and what the take should
   preserve. When source sound matters, use native or documented human
   listening to locate the relevant cues. Record unverified sound or motion
   as unresolved.
2. **Plan the inputs and verify the route.** Identify the supporting assets
   needed for the requested changes and deliverable. Before creating them for
   video, verify that the exact model, operation, and tool support the full
   input combination, including roles, counts, formats, and durations.
   In direct mode, include the source video in that check and follow the
   [source footage contract](../../contracts/video-to-video-inputs.md#source-footage)
   for preservation and approval of any required adaptation. For a
   storyboard-only request, check the inputs for the board. Use direct uploads
   for images and videos when supported, including media showing real people.
   On Lumina, use its native upload. Surface any provider rejection.
   Preserve explicit model pins, conditional/modality limits and native
   Draft/promotion gates. Unknown/unsupported support remains pending; never
   drop a requested input, downgrade a model or switch modes to bypass it.
3. **Prepare the supporting references.** Reuse approved assets or acquire or
   create the ones needed within the authorized scope. An image can define a
   replacement character, product, wardrobe, or location. Audio can supply a
   voice, score, or timing cue. Follow
   [element identification](../../contracts/element-identification.md) and
   [audio-video alignment](../../contracts/audio-video-alignment.md). Apply
   the applicable preflight and registration before submitting each asset,
   storyboard, or video generation. Select the references under the project's
   approval mode before using them and stage the supporting files through the
   verified route.
   Do not create unclear targets or bypass required canon. Changed source or
   reference hashes invalidate dependent requests/reviews/decisions without
   deleting history. Preserve native and supplied audio unchanged unless a
   specific audio edit is authorized; finalization does not authorize processing.
   Default review/count and strict review/count follow production policy.
4. **Prepare the selected mode.**
   - **Direct video reference.** For authorized generation, preserve the source
     master and select the original or approved derivative. In Studio, persist
     that file with hash-bound selection evidence. Upload the selected file
     through the verified route and bind it as the primary reference for
     timing, motion, or staging. In Studio, record a reason to skip
     `storyboard-visual-plan` when the stage is open (`pending` or `review`),
     out of scope, and its prerequisites are complete.
   - **Storyboard.** Use `seedream-storyboard` to map at least one panel to each
     source scene. Add panels for significant action, framing, or staging
     changes. Compare the board with the source from opening to ending, fix
     gaps, and record any required selection under the project approval mode.
     Deliver the reviewed board if that is the requested endpoint. For video,
     translate the selected board's staging and transitions into prompt text
     and keep the board and source footage as planning and review material.
     Boards, panel crops and animatics are never generation references.
     Board-only requests stop at the board and do not acquire video generation
     stages; a board does not unlock an unavailable transformation.
5. **Generate the take.** Use `seedance-prompt` for supported generic changes,
   preserving what each input controls. Bind the approved supporting
   assets in order with the selected tool's syntax. Follow the
   [execution profile](../../contracts/seedance-execution-profiles.md) for
   native Draft or verified preview mechanics. For exact standard 2.5 and Premium,
   set both `resolution: "480p"` and `draft: true`; plain 480p is insufficient.
   Registered production uses `prepare_request.py --register` before submission
   and retains provider IDs and recovery state. Follow
   [Draft and promotion](../../contracts/draft-promotion.md) for selected-task
   promotion and expiry; do not duplicate an uncertain submission.
6. **Review and refine the take.** Compare the source and the take side by
   side, using the board when storyboard mode was selected. Check that the
   requested changes landed and that the intended cuts, motion, transitions,
   and continuity carried through. Check visible text or branding against the
   brief. Use verified native or documented human listening to review audible
   results, checking requested sound and comparing cue timing against the
   source where relevant. Leave unchecked audio unresolved. Refine the affected
   direction or references, review the next take, and record the decision.
