# Paper trading report, NCAA women's basketball

Updated 2026-12-29 09:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 174 | 170 | $16,666 | $242 | +1.5% | -3.19% | -4.62 | 32% | -3.19% | 29% of 160 | FAIL |
| GAP24-K@v1 | 100 | 97 | $9,700 | $-29 | -0.3% | -4.47% | -5.57 | 26% | -4.47% | 24% of 91 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 148 | 144 | $13,406 | $155 | +1.2% | -3.39% | -4.37 | 31% | -3.39% | 27% of 136 | interim |
| LG24-K@v2 | 62 | 61 | $6,100 | $421 | +6.9% | -2.37% | -1.92 | 38% | -2.37% | 23% of 56 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 68 | 68 | $6,800 | $-973 | -14.3% | -1.87% | -2.02 | 43% | -1.87% | 24% of 62 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 153 | $15,023 | $6,243.52 | $421.86 | +6.8% | -1.60% |
| GAP24-K@v1 | 85 | $8,500 | $3,054.88 | $142.68 | +4.7% | -3.37% |
| R24-K@v2 | 129 | $12,093 | $4,761.95 | $266.50 | +5.6% | -1.58% |
| LG24-K@v2 | 54 | $5,400 | $2,081.67 | $185.61 | +8.9% | +0.43% |
| LG12-K@v2 | 61 | $6,100 | $2,706.72 | $-665.12 | -24.6% | -3.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 53, -2.68%, t -1.92 | 114, -3.43%, t -4.40 |
| GAP24-K@v1 | 34, -3.13%, t -2.30 | 60, -5.23%, t -5.29 |
| R24-K@v2 | 48, -2.26%, t -1.61 | 93, -3.97%, t -4.29 |
| LG24-K@v2 | 24, -3.40%, t -1.71 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 54, -3.01%, t -3.21 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 483 games, slope 0.02 (t 1.3), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 483 games, slope 0.07 (t 2.3), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 483 games, slope 0.04 (t 2.1), price moved toward the model in 49%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 46 |
| v1 | 24h | live | ok | 424 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 87 |
| v2 | 12h | live | ok | 398 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 46 |
| v2 | 24h | live | ok | 424 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
