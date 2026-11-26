[![make.fun · u-0xkianno-one-emoji-one-smile-5470751f](https://make.fun/badge/u-0xkianno-one-emoji-one-smile-5470751f.svg)](https://make.fun/bounty/u-0xkianno-one-emoji-one-smile-5470751f?utm_source=github&utm_medium=readme&utm_campaign=u-0xkianno-one-emoji-one-smile-5470751f)
[![rank](https://make.fun/badge/u-0xkianno-one-emoji-one-smile-5470751f/0x-zeze/u-0xkianno-one-emoji-one-smile-5470751f/rank.svg)](https://make.fun/bounty/u-0xkianno-one-emoji-one-smile-5470751f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-0xkianno-one-emoji-one-smile-5470751f)
[![reward](https://make.fun/badge/u-0xkianno-one-emoji-one-smile-5470751f/0x-zeze/u-0xkianno-one-emoji-one-smile-5470751f/reward.svg)](https://make.fun/bounty/u-0xkianno-one-emoji-one-smile-5470751f?utm_source=github&utm_medium=readme&utm_campaign=u-0xkianno-one-emoji-one-smile-5470751f)

# One Emoji, One Smile

🌝 (U+1F31D)

A smiling moon face is warm at a glance and universally understood across cultures. Unlike the default yellow grins, it feels deliberately chosen—offering gentle, calm joy without straying into intimacy or sarcasm.

## Run

Requires Python 3.13 (standard library only, no network, no secrets). Writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (defaults to `/output`).

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Verification

Confirm `entry.txt` is exactly 4 bytes of UTF-8 (`f0 9f 8c 9d`, `🌝` / `U+1F31D` FULL MOON WITH FACE) with no trailing newline:

```bash
python3 -c 'import os; b = open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out", "entry.txt"), "rb").read(); assert b == b"\xf0\x9f\x8c\x9d" and len(b) == 4 and not b.endswith(b"\n"), repr(b); print(len(b), b.hex(), b.decode("utf-8"))'
```
