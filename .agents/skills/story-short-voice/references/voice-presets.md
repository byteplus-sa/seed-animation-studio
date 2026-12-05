# Voice Selection

One skill owns story narration. A preset supplies delivery suggestions, not
voice ownership, account access or authorization to create audio.

## Selection Order

1. Preserve the selected narration master, authorized voice ID and approved
   synthesis settings unless the requested scope explicitly changes them.
2. Apply an explicit voice, style or speed choice only to the requested scope.
   A style change alone never replaces voice identity or resets approved pace.
3. With a new unsettled voice choice, offer General Story, Roblox-style or a
   custom authorized voice. Keep General Story as the existing planning default
   when no specific style is requested; do not infer Roblox style from vertical
   framing, a game setting or the repository name.
4. Use open-pace suggestions only where no speed is already requested or
   approved: General Story 1.12x, explicitly selected Roblox-style 1.05x.
   For a custom voice with unresolved pace, ask before synthesis. Script-only
   work can return the text with settings pending and needs no account access.

## Voice Sources

- General Story has an [example transcript](../assets/voice-reference.txt),
  not a bundled voice recording or pre-enrolled identity.
- Roblox-style has an optional [MP3 reference](../assets/roblox-voice-reference.mp3).
  Its presence is not evidence of permission to enroll, clone or redistribute.
  Confirm permitted use and explicit enrollment scope before uploading it.
- A custom voice uses the caller's compatible authorized voice ID or a recording
  supplied and authorized for enrollment. Do not guess IDs or reuse another
  account's private bindings.

Use the single [Seed TTS 3 setup contract](seed-tts-3.md) for all three choices.
Keep account-specific IDs in private production state, never the catalog or
shared source. Preset selection is task-scoped unless the user explicitly asks
the calling orchestrator to save a nonsensitive preference.

## Revisions And Evidence

For tags-only work, preserve every spoken word, punctuation, voice and speed.
Return only tagged text when requested. Do not add auditions, enrollment,
synthesis or a preset chooser to that narrower request.

A regenerated read requires new timing measurements. Preserving speed does not
guarantee identical word timing; invalidate dependent cues when the take changes.
Keep quality and likeness unverified until actual playback. Missing voice
permission, model access or delivery support results in a script handoff, not
a fallback voice or duplicate submission.
