# Optional Market Card

The market card is optional, brief-led production metadata. It does not select
a genre, animation style, aspect ratio, micro-drama structure or installed
market-pack skill.

Never infer a market from the user's name, location, language of the request
or a repository example. Record only supplied choices; ask when a missing
detail materially affects the requested result. Partial cards are valid.
Distinguish confirmed facts from items needing native-speaker review.

The existing production validator owns the accepted field shapes:

```yaml
market:
  country_region: <requested setting or audience>
  dialogue_languages:
    - language: <requested language>
      variety: <optional variety>
      register: <requested register>
  subtitle_languages: [<requested language codes>]
  audience: <requested audience>
  platform: <requested placement>
  genre_tone: <requested tone>
  cast_appearance:
    cultural_identity: <supplied design context>
    complexion_range: <supplied design choices where relevant>
    wardrobe_norms: <supplied costume context>
  setting: <supplied setting>
  cultural_constraints: [<supplied constraints>]
  content_limits: [<supplied limits>]
  unverified: [<unresolved claims>]
```

The values above are placeholders, not defaults or provider parameters.
Preserve stylized and nonhuman character designs. A named optional `pack`
in inherited metadata does not install or authorize an absent skill.
Legacy episode fields remain compatibility data; animation structure follows
the confirmed brief.

Adapted from the source
[market-card contract](https://github.com/byteplus-sa/seed-cinema-studio/blob/6c1e782a9f30855a8279a12b140237babb6d36b6/.agents/skills/micro-drama/references/market-card.md).
The source orchestrator is not installed here.
