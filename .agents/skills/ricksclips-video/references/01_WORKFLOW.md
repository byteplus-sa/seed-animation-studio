# Workflow — the 4 steps

## Step 1 · Give Claude eyes (references)
Claude has no taste of its own — its taste is the reference you give it.
- Collect 5–10 of the most viewed shorts in the style you want (your own downloads).
- Ask Claude to MEASURE them with its own tools, not to describe them: every frame (contact sheets), cuts vs camera moves, camera motion per second, colour/brightness, caption size and position, loudness (LUFS), words per second, where the hook ends.
- Numbers can be wrong too: a cut detector counts fast camera moves as cuts. Check a few by eye before you trust a number.
- Turn the measurements into written rules (see 02/03/04). Every second of a great short has a rule behind it.

## Step 2 · A team of agents, one job each
- One agent per problem: characters, world, light & colour, logic (who walks through what), camera/director.
- Each agent: own files only (no two agents editing the same file); the main session merges.
- Cost: an agent round can use 100–180k tokens. Simple jobs → a lighter model (e.g. Sonnet); hard, precise jobs → the strongest model (e.g. Opus).

## Step 3 · Hire a director
- Before any camera work, a director agent writes the shot list: who stands where, where the camera goes, which word the camera pushes in on, where the camera TRAVELS instead of cutting.
- Then measure the result (e.g. camera shake: px moved between frames) and compare versions with numbers.
- Check with code: logic + framing checkers on every frame (06_CHECKS.md). No render until they pass.

## Step 4 · You are the judge
- Run a judge agent each round (score characters, world, light, camera, logic, overall /10 vs the reference) — but decide yourself. Reject "logic" complaints that are just cartoon magic; fix only what a viewer would really notice.
- Watch the whole video in playback before saying "done". Use contact sheets
  as supplementary inspection; stills alone do not establish motion or sound.
- Lock the final narration, word timings, and picture duration before mixing.
  Timed SFX use the rendered timeline, not a pre-warp staging clock. Any timing
  change requires a new mix and a new QA pass.
- Use the audio mixer in `09_AUDIO_AND_FINISH.md` only for explicitly authorized
  mixing. Preserve exact-copy audio locks without normalization or resampling.
  Run post-render QA when preparing the final export. Keep pre-render geometry
  gates, and listen to the
  entire encoded result. Do not approve a video from stills or numeric reports alone.

## Time savers
- Render on your own computer: a double-click render script (render.command / .bat) is ~30 s for a preview vs ~1.5 h for 15 s on a cloud machine.
- Never delete a version: v1, v2, v3… each archived; one day the new version is worse and you go back in one click.
- Share approved improvements within the selected project copy's engine.
  Changes to the canonical skill library require separate reviewed scope.
