---
name: brief-intake
description: Interview for material gaps in production briefs, then break down linked scenes. Use for new briefs, directing bibles and scoped revisions. Preserve supplied sources and confirmed choices. No generation.
---

# Brief Intake

Translate intent into a usable creative direction. Genre is context, not a
lookup key that selects a look. Preserve the user's existing creative choices
and authorization; distinguish recommendations from confirmed decisions.

Format, genre, medium, audience, language and delivery are independent choices.
Use the shared [production brief](../../contracts/production-brief.md) and
[production profiles](../../catalog/production-profiles.json) contracts.
Keep `project.md` canonical; a
HyperFrames `BRIEF.md` adapter is not a second editable brief. Do not overwrite
an existing user-authored HyperFrames brief; flag conflicts for reconciliation.
Validated manifest-backed units use generated, hash-bound adapters.

Record `review_mode: default|strict` independently of `approval_mode`. Missing
means `default` for new actions; invalid values fail. An explicit unit-brief
override applies only to that unit; shared canon keeps project mode. Default
uses minimal inline preflight and final-output sanity, one image unless another
count is requested, and no full prompt-review report/checklist unless required
checks apply. Native Draft-first for exact standard 2.5 and Premium and applicable performance checks
remain required in both modes. Strict retains the full workflow. Do not infer
strict from approval mode or turn a review preference into consent or a lock.

Use the selected format and preserve the script, medium, pacing and ending. New micro-drama projects use the neutral profile. Historical projects keep their recorded defaults; see the production brief contract.

## When to use

Use during project development, when a brief needs sharpening, or when the user
requests recommended directing choices. This leaf capability writes a brief or
proposal; it does not invoke other skills or generate media.

## 1. Read intent and constraints

Read the brief, available sources, prior answers and confirmed decisions first.
Use the table to interpret them, not as a questionnaire:

| Input | Question it answers |
| --- | --- |
| Audience and context | Who sees it, and where or under what viewing conditions? |
| Intended reaction | What should the viewer feel, understand, remember, or do? |
| Central visual idea | What specific event, contrast, image, or recurring action carries that reaction? |
| Story/product truth | Which supplied facts, characters, relationships, and claims must remain accurate? |
| Target market (optional) | Country or region, dialogue language and variety, subtitle languages, platform and audience; user-defined and free-form, never assumed (see the production brief contract) |
| Production format | Explicit format or selected workflow; otherwise general narrative, not assumed micro-drama |
| Medium and delivery | Preserve medium, duration, aspect, resolution and frame rate independently; provider capabilities do not follow from canvas dimensions |
| Constraints | Runtime, format, available references, delivery needs, forbidden changes |
| Tone/genre references | What useful quality is being borrowed, and which convention should be avoided? |
| Confirmed decisions | Which axes and identities are already accepted? |
| Where the feeling lives | Which channels carry the intended feeling: performance, sound, light, framing, edit, literal effects or a combination? |
| Source bible | Is there a source text, script, brand book or prior canon whose lines and details must survive every stage? |
| Quality bar | Whose reaction is the bar: a named person, the user's own taste, or a past version of the user? |
| Sound plan | Does anyone speak on camera, or is the sound ambience, score or silence? |
| Look | Is this preservation/conform, a requested look, or delegated art direction that can propose a custom palette, lens or capture-format look? |
| On-screen copy | Which titles, captions, CTA, logo or end card does the piece carry, and is any label required? |

When a tone or genre reference is a **concrete brand video ad or other footage**
(URL, campaign name, or user-supplied file) meant for visual or motion
inspiration, record it under constraints or creative intent and **hand off** —
this skill does not download or analyze media. Downstream work must obtain
decodable local media for native inspection, with timestamped visual evidence
and local timing measurements. Route a reference-led remake or adaptation to
`template-factory` for native keyframe inspection and direct video reference
by default. Use storyboard mode if the user explicitly requests it. Prepare
supporting assets as needed and preserve the selected production format, unit
brief, and privacy constraints.

**Decide what the next reply owes the user.** A gap is material if plausible
answers would change what the audience understands, what happens in a scene,
or what the requested work must preserve. A one-line brief can be clear; a
long brief can still omit whose discovery the ending is. Missing genre, lens
or delivery specs need not hold up a story decision.

- **Interview first** when a material choice is unanswered and not delegated,
  or when the user asks to be interviewed. Ask **1-3 short questions**. With
  no usable brief, start with what they're making, for whom and to what end.
  Otherwise name the open choice in the user's terms: "When the door opens,
  should we recognize who's outside, or only see what they left?" Offer useful
  options or "you can leave that choice to me." If fidelity depends on a missing
  passage, ask for it rather than guessing. End the reply there and wait:
  no assumed answers, treatment, bible or scene breakdown alongside the questions.
- **Continue from the answer**, even if partial, out of order or given in
  ordinary prose. Carry forward what it settles and which choices the user
  delegates. Ask only about a *remaining* material gap. For a requested
  interview, follow the user's pace, including one question at a time or a
  request to wait before drafting. If they're checking an answer, wait for
  it; don't repeat the question. Do not reconfirm known facts just to move on.
- **Answer directly** when the relevant choices are known or the user has
  delegated them. Leave incidental unknowns open; label consequential
  delegated choices as proposals. For a clear single prompt or edit, return
  just that result under the existing locks, even when it belongs to a series.

For delegated creative authorship, invent in-scope fictional staging, actions,
imagery, performance intentions and visual metaphors that serve the brief.
Label additions as creative proposals, not established source facts or user
approvals. Preserve factual claims, supplied scripts, identities, source edits
and explicit locks. A source-preserving task changes only its authorized
`may_change` scope; creative delegation does not reopen protected material.
Keep proposals within the selected production/unit scope and preserve shared canon.

Three questions sharpen a dramatic brief without adding a questionnaire.
Answer them from the brief when you can and ask only when the answer changes
the result:

- **Where does the feeling live?** Suggestion, spectacle, absurdity, intimacy
  and counterpoint are equal tools. Choose their scale and frequency from
  intent, without a ceiling on stylized imagery or a minimum spectacle quota.
  Preserve quiet observation when requested; maximalism need not be reduced
  to a single symbolic image. Fast, loud or saturated is not inherently better.
- **Is there a counterpoint?** A location, prop or sound that plays against
  the genre can suggest a fictional world's rules without dialogue (an exam
  held in a barn may suggest improvised care, not prove there are no clinics). Propose one only
  when it serves the reaction.
- **What is the bible?** When a source exists, list the lines, images and
  details that must survive, and recheck them at script, generation, edit and
  music. Fidelity to the source is a confirmed decision, not a style.

State the creative spine in one sentence: **For [audience/context], show
[specific idea] so the viewer [intended reaction].** This is an aid to reasoning,
not mandatory output syntax. A static asset can use a visual contrast rather
than a narrative event; a sound-only brief can use a sonic idea.

### Full multi-scene brief

Once material choices are settled or delegated, return three compact sections
for a full multi-scene brief. Respect a narrower request or supplied format.

- **Creative Bible** — State the premise, audience response and visual and
  sound direction. Include relevant characters, world and design invariants.
- **Scene Breakdown** — Follow the audience through the scenes in order.
  Connect each action or hold to its purpose, the state it leaves and a
  visible or audible check.
- **Project Rules** — Separate confirmed locks and prohibitions from proposed
  choices. Identify allowed variation, local exceptions and the source or
  approval behind each constraint. Keep unresolved decisions explicit.

For authorized project creation, save all three sections as brief prose.
Keep shared direction in `project.md`. With a validated active `production.json`,
put the selected unit's scenes and local exceptions in its source brief.
Only confirmed shared decisions belong in project-wide `locked` metadata.
Without a manifest, keep them in `project.md`. Update only the requested
scope in existing projects. Never edit a generated `BRIEF.md` adapter.
Chat-only briefs stay inline.
If a requested save has no clear, writable destination, return the prose
inline and explain what is missing. Only report a save after verifying it.

### Scope and handoff

**Does the direction need to carry across scenes or assets?** When linked
scenes or deliverables need shared direction, or the user asks for a directing bible,
give the smallest useful bible once the brief is ready. A still, a sound cue
or an observational hold need not become a story.

Start with what the audience should perceive. Turn that idea into a few visible
or audible rules. Say where each applies or stops and what to look or listen
for, using existing scene or asset names where available. For a supplied bible,
extract just the applicable direction with its page, section or beat; keep
the script's words and event order. Surface
conflicting sources with both locators. Mark delegated additions `proposed`,
not canon or locks. A footage reference stays a reference for inspection by
its owner, not evidence of something seen or heard at intake.

**For a multi-scene brief, give the ordered scene breakdown inline in that
reply.** Shared rules or a single example scene aren't a breakdown. For a
supplied script or outline, keep its words and event order. Cite its existing
scene IDs or, if unnumbered, its sections or quoted beats. Separate proposed
staging from what the source says. When authoring an original, give a
**proposed outline** around any supplied beats. Keep their order and number unnamed scenes
yourself; these numbers are navigation, not source IDs.
For each scene, say what it does for the audience, what moves or holds,
what changes or stays true, and the visible or audible detail that lets the
audience tell. Include timing only where it matters (for example, the first
glimpse on the last beat), not invented seconds or a shot list.

Separate stable design from what can change or remain held: a model sheet can
fix the coat silhouette without fixing the wearer's pose or the scarf's position.
Keep a reveal on its scripted beat even when the object exists from the start.
Use the chosen medium; a hold needs no extra action, lens choice or narration.
Keep the bible inline unless project writes are in scope. For authorized
updates, use `project.md` prose for shared direction and refer to approved
design in canon. Put a local application in the selected unit's existing
[scene or continuity record](../../contracts/production-development.md) when
that record is requested. The bible needs no shot list or new approval round.
Pass on only the applicable cue and what to check. Rule labels, rationale and
review notes stay out of model prompts. Text specifies intent; only playback
or listening can establish how a timed or audible cue actually reads.

For new or materially revised moving-image work with an unresolved premise,
settle a compact premise: intended audience response, what carries attention,
and why the ending matters. Attention may come from curiosity, texture,
recognition or sustained observation, not necessarily conflict or a reversal.
Use supplied writing first. If a material premise choice is open, use it for
the interview; develop alternatives when exploration or authorship is requested.
Do not reopen a settled premise for a single-prompt edit.

## 2. Settle the production-critical defaults early

Once ready to propose a moving-image brief, include the applicable choices
below. Each is a proposal with a reason until confirmed. When the brief already
settles one (a "silent" spot is `silent`), record it in one line without a
question; static images and sound-only briefs skip the ones that do not apply.

- **Audio route.** Choose by sound ownership, not the presence of speech.
  `native` serves on-camera dialogue and requested diegetic sound, including
  wordless scenes; `picture_only` serves an exact master or controlled post
  sound, with silent picture and the authorized bed added in post; `silent`
  preserves purposeful silence. Separate lip-sync audio remains opt-in:
  use `lipsync_audio` only for a requested separate dialogue track. Preserve
  accepted routes. If sound ownership materially changes the requested result,
  ask during intake before drafting, unless the user delegated that choice.
  If it has no bearing on the writing requested, leave it open.
  Wordless scenes may use native sound. Confirm supported controls;
  native audio may add unwanted speech or music despite exclusions. A post
  bed needs cue alignment to the measured cut, not a promise of frame sync.
- **Look.** For delegated art direction, propose a custom palette, lens
  character or capture-format look when it serves the idea; no preset name
  is required. A neutral or ungraded look is equally valid. For technical
  conform or source-preserving work, retain original colours and optics
  without added grade, grain, halation or vignette unless that axis is
  authorized to change. Preserve approved palettes and explicit ungraded
  delivery. Record the proposed route: video texture/format treatments belong
  in post; a generation-time colour or lens proposal must say what it changes.
- **Sound and editorial intent.** Before generation, name a few picture-and-sound
  beats: what the edit reveals, withholds or emphasizes, and whether sound leads,
  accompanies, contrasts or falls silent. These are provisional intentions,
  not final cue times or a requirement to acquire audio early. Conform final
  cues to the measured edit and verify by actual playback/listening.
  For ads and TVCs too, choose coverage from the idea, not five-second
  sequences, mandatory moves or a standout-image quota.

Also list the on-screen copy as post overlays: generated footage stays
text-free, and no "AI-generated" or "fictional" label is added unless the user,
platform or brief requires it.

## 3. Choose the appropriate depth

- **Ready brief:** give one compact treatment tied to the creative
  spine and the axes needed to execute it. Settle sound ownership and any required look. For ordinary video, state what happens and how the viewer can tell. Add camera, lighting or energy language only when it carries a choice. Do not
  produce alternatives or a questionnaire merely because a project is new;
  resolve an open premise as above before treating a direction as settled.
- **Exploration:** when the user asks for directions, alternatives, or help
  choosing a concept, offer two materially different treatments. Distinguish
  them by central idea, viewpoint, or emotional strategy, not a lens or palette
  swap. Each names its idea, key visible/sonic moment, rationale, and tradeoff.
  Do not generate either or treat a recommendation as selection.
- **Full Q&A (opt-in):** use the interview turns above, going deeper on the
  choices the user wants to explore. An invitation to ask is not a request
  for a treatment with the answers filled in.

For example, an invitation to feel welcome might use a subjective doorway view
with people making room, or a still overhead table accumulating personal objects.
The alternatives change the storytelling mechanism; warmer versus cooler grading
of the same shot does not constitute two treatments.

## 4. Derive applicable axes from the idea

Every recommended choice needs a concrete visible or audible purpose and a
tradeoff where it affects feasibility. Choose coherent instructions over an
exhaustive preset stack. A held two-shot can preserve a relationship with a single sentence. Select axes independently and leave incidental choices open.

| Axis | Derivation | Composition hint for a calling agent |
| --- | --- | --- |
| Structure | Narrative development needs an event and progression; one-off static assets do not | `scene-craft` |
| Acting | Specify an observable reaction/tactic only if a performer matters; match detail to framing | `seedance-acting-console` |
| Camera | Choose viewpoint, framing, movement or stillness that reveals the central idea; repetition and variety are both available | `seedance-shot-design`, then `seedance-camera-presets` |
| Lens | In delegated art direction, propose custom perspective, separation and optical character; preserve source optics and lens locks in scoped edits | `seedance-lens-presets` |
| Lighting | Motivate a source and its direction, and let it change meaning across the scene | `seedance-shot-design`, then `seedance-lighting-presets` |
| Grade | Propose a custom look within delegated art direction; preserve approved palettes and ungraded conform/source edits; disclose prompt versus post route | `color-grade-palettes` |
| Pacing | Give the action enough time; stillness, repetition, contrast, and escalation are choices | `seedance-pacing-presets` |
| Staging | Define geography only when action or relationships depend on it | `blocking-map` |
| Medium | Preserve requested medium; propose only when the idea benefits from that choice | `seedance-prompt` |
| Audio | Record the audio route (native, picture only, lip-sync audio, silent); separate lip-sync audio remains opt-in | `seed-audio-prompt` |

These hints do not require loading sibling skills. Never require acting for a
product-only still, a camera move for an audio brief, or a speed ramp because a
genre is energetic. Genre examples such as noir concealment or comic reaction
holds are optional creative heuristics, not model requirements or performance
claims. A bright noir comedy can use information withholding in cheerful light;
it need not inherit a neon palette or fear performance.

For hybrid briefs, combine compatible intent, not the first matching genre row.
When signals truly conflict, preserve explicit choices and identify the smallest
remaining decision. Explain what each interpretation would make the viewer feel.

## 5. Confirm and persist the right scope

Present the proposed direction with reasons, then identify decisions actually
requiring acceptance: a new concept, a changed lock, or an impactful assumption.
For project work, read `approval_mode` from `project.md`. In `approve_for_me`,
the agent may confirm disclosed creative defaults against the brief and record
their rationale; in `ask_for_approval`, leave them proposed until the user
accepts the displayed set. Neither mode answers a material intake question
or overrides a requested interview. Do not demand a fixed checklist of confirmations
for prompt-only drafts. Silence and an undisplayed default do not approve a
set. An explicit acceptance of a displayed set confirms that set. Existing task
instructions can already establish an accepted choice; do not request it again.

When creating a micro-drama project, write `profile_revision: 2` in the shared `project.md`. Only add `episode_recipe: serial` for a selected serial recipe. An existing unversioned project retains revision 1.

When project-file updates are in scope, record shared choices in `project.md`.
Keep unit exceptions in the selected unit brief. For example:

```yaml
creative_intent:
  audience: first-time visitors
  reaction: feel welcome
  central_idea: a crowded table makes room for one more place setting
  feeling_lives_in: the space the family makes, not anyone's words
  quality_bar: the user's memory of their grandmother's table
  on_screen_copy: end card with the dinner date, added in post
  source: user_confirmed
directorial_axes:
  energy:
    value: restrained
    rationale: a quiet welcome reads as warmth, not spectacle
    source: proposed
  camera:
    value: overhead start, slow lateral drift as each setting arrives, low-angle hold on the extra place
    rationale: the change in shared space carries the welcome, and the final hold lands it
    source: proposed
  lighting:
    value: warm overhead lamp as the one source; the extra place catches the light last
    rationale: the light moves attention to the new place
    source: proposed
  grade:
    value: ungraded, original model colours
    rationale: the warm lamp already carries this quiet treatment; a post look adds nothing here
    source: defaulted
  audio_mode:
    value: picture_only
    rationale: an ambience-and-score piece; native audio can add speech or music, so the bed is built in post
    source: user_confirmed
    approval_evidence: "User accepted silent picture with a post ambience bed."
locked:
  audio_mode: picture_only
```

`proposed` means recommendation; `defaulted` means a disclosed working assumption;
`agent_confirmed` is a mode-authorized brief decision, and `user_confirmed`
records an explicit user choice. Only confirmed choices enter `locked`, and an
agent cannot replace a `user_confirmed` lock. Preserve prior evidence for unchanged
choices. Scene overrides carry their own value/source/evidence and do not overwrite
project-wide locks. For a one-axis revision, change that axis and identify any
actual downstream dependency; do not reopen the whole brief. In prompt-only or
chat-only work, return the proposal without creating project files.

## Worked repairs and checks

Read [worked repairs](references/worked-repairs.md) when a brief needs an interview,
a proposed outline has no scene cues, a proposal feels generic,
a shared design gets confused with a beat-specific hold or reveal,
a hybrid brief produces competing defaults, alternatives differ only in style,
or an ad brief leaves its sound and shot structure to the edit.
These are hypothetical teaching cases, not measured generation outcomes.

On a question turn, check that each answer would make a difference and stop.
On a proposal turn, check that the proposal serves the stated reaction, names a
specific idea, says where the feeling lives, respects constraints, accepted
choices and any source bible, and addresses sound or look when relevant.
Resolve audience response, attention and
ending when open; alternatives differ in mechanism, not palette alone.
Unknowns remain labeled; recommendations remain unapproved until a
mode-authorized decision is recorded. Evaluate the reasoning and usefulness,
not exact headings.
