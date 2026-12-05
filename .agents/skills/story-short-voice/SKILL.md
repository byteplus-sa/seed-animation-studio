---
name: story-short-voice
description: Write and synthesize story-short narration with selectable General Story, Roblox-style or custom voices. Use for voice selection, narration, auditions and tagged revisions with Seed TTS 3.
---

# Story Short Voice

Use the selected authorized voice and any approved delivery reference. Keep
voice identity separate from delivery style. Read [voice selection](references/voice-presets.md)
when choosing or changing a preset.

| Selection | Delivery preset | Voice identity |
| --- | --- | --- |
| General Story | Expressive story read; propose 1.12x only when pace is open | Existing authorized voice, or an explicitly chosen authorized voice |
| Roblox-style | Brisk storytime read; propose 1.05x only when pace is open | Keep the selected voice; the [bundled reference](assets/roblox-voice-reference.mp3) is an optional, separately selected enrollment source |
| Custom authorized voice | Requested direction and speed; ask before synthesis if pace remains unresolved | User-selected compatible voice ID or authorized recording |

Explicit requests and approved voice/speed take precedence over these presets.
For a new read with an unsettled choice, offer the three options once. If no
special style is requested, retain General Story as the planning default.
Do not interrupt a tags-only or bare-script request with a selection menu.
Selecting Roblox-style does not itself select the bundled voice or authorize
enrollment. Read [Roblox-style direction](references/roblox-style.md) only for
that selection. There is no second voice skill to invoke.

## Write and direct the narration

Preserve the supplied words and punctuation when adding tags or regenerating an approved script. When writing from a premise, open with a concrete hook, keep the actions easy to picture, and give the final turn a beat of its own. Match the requested language, audience, and duration.

Place documented Seed TTS 3 tags before the sentence or phrase they direct. A suspenseful read might move from `[worried]` through `[curious]` to `[reassuring][soft]`. Give adjacent beats distinct intentions when the story calls for a change. Use vocalizations only when they serve the performance. Keep titles, timestamps, and production instructions outside the spoken text. Follow the [audio tag guide](https://docs.byteplus.com/en/docs/byteplusvoice/audiotags) for the selected interface.

## Audition an unsettled read

For an in-scope audition, take a short excerpt from the actual script. Choose the hook and one change of intention, including a difficult name or place if there is one. Use the selected authorized voice and intended native speed. Put the intended supported delivery tags in the paste-ready excerpt when testing an emotional turn. Preserve the excerpt's words and punctuation so the audition tests the performance the audience will hear. If the voice and direction are already selected for a full read, carry them straight into synthesis.

Listen to the saved audition and note the hook's pace, where the emotion turns, and how the name sounds. Record the measured duration and the voice, speed and tag choices used. Compare the script and transcript for wording. Investigate a name mismatch by listening at the affected time and checking the supplied pronunciation before changing anything. Mark delivery and pronunciation unverified when playback is unavailable. Carry the selected settings into the full read when that synthesis is in scope.

## Generate through MCP

For an audio request, discover the connected model and verify that the tool supports Seed TTS 3, native speed, and audio delivery the client can save or attach. Use `dola-seed-tts-3.0` where the tool accepts a model. Reuse the customer's compatible, authorized `voice_id`. When a new voice ID is needed, see [Seed TTS 3 setup](references/seed-tts-3.md) for enrollment and the request mapping.

Submit one synthesis with the approved words and selected voice. Set `voice_settings.speed` to the requested or approved speed, otherwise the selected preset's open-pace value. Resolve an unset custom pace before synthesis. Save the audio and check playback, wording, and measured duration. For a tag-only revision, carry over the existing voice and synthesis settings. For a job-based server, follow the existing job to completion. If delivery is uncertain, retain its identifiers and reconcile that request before any retry.

When asked to make a reusable voice reference, produce a short, clean spoken clip with an original script and a matching plain transcript. Use 24 kHz mono PCM WAV when the available tools support it. This [example script](assets/voice-reference.txt) shows the target length and delivery.

## Hand off the script

For a script-only request, return the complete narration and native speed. Honor a request for bare narration text. If audio was requested and a required model, voice ID, native speed control, or delivery capability is unavailable, give the complete paste-ready narration, **Seed TTS 3.0** (`dola-seed-tts-3.0`), the native speed, and the authorized voice ID if available. Point to the enrollment instructions when the caller needs an authorized recording. State the missing prerequisite in one sentence.
