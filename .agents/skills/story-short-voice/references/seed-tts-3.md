# Seed TTS 3 setup and delivery

## Reuse or enroll a voice

Reuse an authorized Seed TTS 3 voice ID from the destination account when available. For a requested enrollment, submit the clean recording supplied for this use. Pair it with a verbatim transcript if the enrollment interface requests one. The [example script](../assets/voice-reference.txt) shows how to prepare a short speech-only reference from an original story.

For the Roblox option, the [bundled MP3](../assets/roblox-voice-reference.mp3)
is only a potential enrollment source. Confirm permission to enroll and use it;
do not infer a grant from the file being present or from selecting a style.
Reuse an existing compatible authorized ID without enrolling again. Inspect the
recording and prepare a verified transcript if required; the General Story
example script is not the transcript of this MP3.

Use the account's supported enrollment method. [Voice Registration](https://docs.byteplus.com/en/docs/byteplusvoice/seed-tts-3-0-voice-cloning-register) documents the API path and recording formats. For API enrollment, set the recording language. US English uses `1`. Check the playable preview and confirm Seed TTS 3 readiness with [Voice Query](https://docs.byteplus.com/en/docs/byteplusvoice/seed-tts-3-0-voice-query). Pass the resulting authorized ID as `voice_id` in later synthesis. An audio file goes to enrollment, and the synthesis tool uses the voice ID. Keep enrollment and synthesis credentials in the private client or provider configuration.

If a new authorized source contains music or effects, extract the narrator track using the available stem-separation tool and check the words and cut boundaries before enrollment. Seed Audio 1.5 supports audio track separation with a source mix and a prompt requesting a single narrator stem. Use the destination tool's documented input and output fields. [Seed Audio 1.5 tutorial](https://docs.byteplus.com/en/docs/modelark/seed-audio-1-5)

## Synthesize and save

For a connection exposing `seed_tts_generate` with an `input` wrapper, the request takes this form.

```json
{
  "input": {
    "model": "dola-seed-tts-3.0",
    "voice_id": "<authorized-voice-id>",
    "text": "<narration with supported tags>",
    "language_code": "en",
    "voice_settings": {
      "speed": 1.12,
      "similarity_boost": true
    },
    "output_format": {
      "format": "mp3",
      "sample_rate": 24000
    }
  }
}
```

Match the narration language and the tool's live schema. Set the speed from the approved performance or explicit request. The example uses 1.12× only for General Story with open pace; a selected Roblox-style preset proposes 1.05× only when pace is open. Resolve custom settings through [voice selection](voice-presets.md). Enable `similarity_boost` only with a compatible cloned voice. Use `text_normalization: false` when the user requires literal readings of numbers or dates and the setting is supported. The [HTTP synthesis reference](https://docs.byteplus.com/en/docs/byteplusvoice/seed-tts-3-0-http-streaming) documents the supported controls.

For a reusable WAV reference, request native 24 kHz PCM when supported and save the inline audio bytes before wrapping them in a WAV container. Match the actual PCM encoding and keep its samples intact. If a result is already a playable file, save it in its native format unless the task needs conversion. Hash or decode the saved file to verify delivery. A transcript check verifies the words. Playback is how to judge expression, pronunciation, and likeness.
