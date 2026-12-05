# Checks — run with code, every frame, before every render
Reference implementation: `code/src/engine/check/` (check_logic.ts, check_framing.ts, gates.ts).

## Logic (hard gates)
- Person walking into / through another person, a car, a wall, a shelf, a table.
- Hand inside a shelf; hand not on the cart handle it is pushing; cart through cart.
- People, carts, cars not standing on the floor; baskets sinking into the floor.

## Framing (hard gates)
- Subject's face/head cut by the frame edge.
- Camera inside geometry (walls, cars, carts, under the floor) or < 0.5 m from a head in view.
- Subject hidden for ≥ 5 frames, or a foreground person covering the subject.
## Framing (warnings)
- Subject off-centre, too small/too big, feet cut, no headroom, face under the caption, signs unreadable.

## Rule
No render while a hard gate fails. A waiver only with a written reason you (the human) accepted.
Measured example: version 2 of our first video had 7,906 framing errors on 1,511 frames; version 3 had 0.

## Final encoded-video gate

**Inspect the media after rendering as well as the geometry before rendering.**
Run `code/src/engine/tools/qa_video.py` with expected export specs and explicit
planned transitions. The complete schema and commands are in
`09_AUDIO_AND_FINISH.md`.

- Review black/white frames, freeze spans (including the final frames), and
  unexpected scene-change spikes.
- Verify narration is present, audio duration matches the picture, integrated
  loudness is within 1 LU of the chosen target, and true peak is at most -1 dBTP.
- Preserve captions and the existing camera grammar; a deliberate hold or
  transition can be approved with a narrowly scoped, written reason.
- Use `--allow-silent` only for intentional silent previews, never to pass a
  missing narration track in a final deliverable.
- Exit code 1 means findings require review; exit code 2 means the check failed
  to run. Neither is a pass. Automated success still requires full-video visual
  inspection and listening.
