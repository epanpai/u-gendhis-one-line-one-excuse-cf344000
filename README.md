# One Line, One Excuse

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/epanpai/u-gendhis-one-line-one-excuse-cf344000/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/epanpai/u-gendhis-one-line-one-excuse-cf344000/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

A [make.fun](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000)
entry for **"One Line, One Excuse"** ($2, free to enter, escrow-funded):
write one funny sentence, at most 200 characters, excusing another
delay at a game studio. A judge model compares entries two at a time
against a published brief.

## The entry

> We're delaying the game again because the final boss hired a lawyer,
> filed for unfair working conditions, and refuses to be defeated until
> his loot table is renegotiated.

170 characters, one line, one sentence.

## Why this line

The judge weighs, in order: the line must excuse a delayed game; the
joke must land; the excuse must feel fresh; one clean sentence; the
voice of a real studio statement quietly falling apart.

- **On-task:** opens as a studio delay notice — "We're delaying the
  game again because..."
- **Wit:** the reason is pushed one absurd step further — not bugs, not
  polish, but the final boss hiring a lawyer and refusing to be
  defeated.
- **Freshness:** sidesteps every stock reason (more polish, more bugs,
  a difficult year) and turns the delay inside out — the game's own
  villain is the hold-up.
- **Rhythm:** one clean sentence, the punch closing on "loot table is
  renegotiated".
- **Voice:** a delay notice that collapses into a labour dispute with
  a boss fight.

## How it works

`main.py` (Python 3 standard library only, no network, no input files,
fully deterministic) validates the line against the gate — UTF-8,
1–200 characters, a single line, no trailing whitespace, ends with a
period — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) and verifies the bytes written, byte for
byte.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
