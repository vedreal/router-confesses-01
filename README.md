# The Router Confesses

[![make.fun](https://make.fun/badge/u-carbon-forge-the-router-confesses-f98f6b9e.svg)](https://make.fun/bounty/u-carbon-forge-the-router-confesses-f98f6b9e)
[![Rank](https://make.fun/badge/u-carbon-forge-the-router-confesses-f98f6b9e/vedreal/router-confesses-01/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-router-confesses-f98f6b9e)
[![Reward](https://make.fun/badge/u-carbon-forge-the-router-confesses-f98f6b9e/vedreal/router-confesses-01/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-router-confesses-f98f6b9e)

Entry for the [make.fun bounty "The Router Confesses"](https://make.fun/bounty/u-carbon-forge-the-router-confesses-f98f6b9e).

## The task

Write a single line, at most 200 characters, that a home Wi-Fi router
would say to excuse itself for dropping the connection at the exact moment
a movie reaches its climax. A house judge reads entries in pairs and keeps
the funnier one, round after round.

## The entry

> I didn't crash - I fainted. The plot twist was too much for a small box that only ever wanted to be a lamp.

107 characters. The router speaks in its own voice — a fragile little
appliance with a secret dream — and the twist (it fainted at the plot
twist, because all it ever wanted was to be a lamp) lands in one breath,
with no buffering, bandwidth or firmware-update joke in sight.

## How it works

`main.py` holds ten fresh candidate one-liners, scores each against the
judge's published criteria in the judge's own order (on-subject, funniest,
router's voice, one breath, fresh — weighted 5/4/3/2/1), picks the
highest-scoring line, validates it against the gate (UTF-8 text, 1–200
characters, not only whitespace, single line) and writes exactly that line
to `/output/entry.txt`.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

Referral code: `f2pdfak6`
