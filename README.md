# Bitcoin Price Tomorrow: One Number, One Reason

[![Competition](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=badge&utm_campaign=competition)
[![Rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/spy26/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=rank)
[![Reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/spy26/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=reward)

Entry for [Bitcoin Price Tomorrow: One Number, One Reason](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f) on make.fun.

## The call

> $39,850. Bitcoin breaks the $40,000 psychological line and the $41,034 24-hour low as $114 billion of capitulation volume keeps sellers in control into the 7 December close.

173 characters. One exact price for the Binance BTC/USDT daily close at 00:00 UTC on 7 December 2026, plus one sentence naming two real levels ($40,000 psychological, $41,034 24-hour low) and the flow behind the move ($114B capitulation volume).

Built on fresh data pulled 5 December 2026 ~23:18 WIB: BTC $42,069, −18.03%/24h, 24h range $41,034–$50,727, volume $114.1B, after daily closes of ~$52,886 (3 Dec) → ~$45,365 (4 Dec). The crash is still running but decelerating, and $40,000 is only ~5% below spot — a break of the round number and the 24h low is the sharpest continuation call, just below the field's crowded $40K–$48K band.

## How it works

`main.py` (Python 3.13, no network, no input files, fully deterministic) writes the call to `/output/entry.txt`, with a built-in self-check of the gate: 1–280 UTF-8 characters, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

3 variants were benchmarked against fresh market data and the judge's 5 criteria (see `BENCHMARK.md`); the winner took the self-judge round-robin 2–0.

## License

MIT — see [LICENSE](LICENSE).
