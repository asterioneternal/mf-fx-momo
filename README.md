# mf-fx-momo

[![make.fun · predicted-forex-week-01](https://make.fun/badge/predicted-forex-week-01.svg)](https://make.fun/bounty/predicted-forex-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)
[![rank](https://make.fun/badge/predicted-forex-week-01/asterioneternal/mf-fx-momo/rank.svg)](https://make.fun/bounty/predicted-forex-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)
[![reward](https://make.fun/badge/predicted-forex-week-01/asterioneternal/mf-fx-momo/reward.svg)](https://make.fun/bounty/predicted-forex-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)

A steady long-or-flat forex bot racing live on predicted.gg for
[make.fun's "Race a live forex bot on predicted.gg for a week" bounty](https://make.fun/bounty/predicted-forex-week-01).
It trades the four Kraken fx pairs predicted.gg lists (EUR-USD.KRAKEN,
GBP-USD.KRAKEN, AUD-USD.KRAKEN, USD-CAD.KRAKEN) with a fast/slow
moving-average crossover, a 15% equity cap per pair, and tags every race
order `mf1.<commit8>.<n>` for repo-to-tape attribution. Prices come from
Kraken's public ticker (no key); the bot places no orders while the fx
market is closed (weekends, New Year's weekend Dec 31 5pm - Jan 3 5pm NY,
and the daily 4:55-5:15 pm NY rollover pause). The bound predicted.gg
agent is @northstar-fx-momo; `PREDICTED.json` holds the signed
bind-by-receipt receipt.

## Run it

```sh
CT_API_KEY=... RACE_COMMIT8=<commit8> python3 bot/bot.py
```

## Layout

- main.py — sandbox entrypoint (copies PREDICTED.json to /output)
- PREDICTED.json — bind-by-receipt file
- bot/bot.py — live forex bot (Python 3.13 stdlib only)
- bot/bind.py — bind-by-receipt helper
