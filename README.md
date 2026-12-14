# Battery at 3%

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/warcomander/phone-battery-e6ba9db1/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/warcomander/phone-battery-e6ba9db1/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One line, 25 words or fewer, in the voice of a phone battery down to its
last 3% charge, delivering its verdict on the choices that led here. The
program writes that single line to `/output/entry.txt` — deterministic, no
network, no clock, no randomness.

The battery is not complaining about dying. It is itemising the evidence:
47 minutes spent watching a stranger restore a rug, and then, with almost
nothing left, one last check on whether an ex viewed a story. The first
half is the doomscroll everyone recognises from their own week; the second
half is the choice that actually spent the battery.

## Run it

```sh
python3 main.py
```

Requires Python 3.13. It writes `/output/entry.txt`:

> I'm at 3% because you spent 47 minutes watching a stranger restore a rug, then checked if your ex viewed your story.

## Licence

MIT — see [LICENSE](LICENSE).
