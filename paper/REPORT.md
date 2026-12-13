# Paper trading report, NCAA women's basketball

Updated 2026-12-13 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 110 | 107 | $10,455 | $491 | +4.7% | -2.82% | -3.04 | 38% | -2.82% | 27% of 96 | interim |
| GAP24-K@v1 | 59 | 57 | $5,700 | $231 | +4.1% | -4.04% | -3.42 | 32% | -4.04% | 22% of 50 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 94 | 93 | $8,737 | $904 | +10.3% | -3.07% | -3.01 | 37% | -3.07% | 26% of 82 | interim |
| LG24-K@v2 | 40 | 40 | $4,000 | $742 | +18.5% | -1.88% | -1.29 | 48% | -1.88% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 43 | 43 | $4,300 | $149 | +3.5% | -1.97% | -1.58 | 49% | -1.97% | 22% of 37 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 92 | $9,012 | $3,341.47 | $421.13 | +12.6% | +0.24% |
| GAP24-K@v1 | 47 | $4,700 | $1,496.36 | $338.52 | +22.6% | -1.75% |
| R24-K@v2 | 81 | $7,672 | $2,850.88 | $425.10 | +14.9% | -0.96% |
| LG24-K@v2 | 34 | $3,400 | $1,102.92 | $235.23 | +21.3% | +1.67% |
| LG12-K@v2 | 37 | $3,700 | $1,576.30 | $215.48 | +13.7% | -4.50% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 28, -1.43%, t -0.63 | 78, -3.32%, t -3.45 |
| GAP24-K@v1 | 17, -2.49%, t -1.08 | 39, -4.71%, t -3.44 |
| R24-K@v2 | 24, -1.36%, t -0.56 | 69, -3.66%, t -3.39 |
| LG24-K@v2 | 13, -2.83%, t -0.85 | 27, -1.43%, t -0.95 |
| LG12-K@v2 | 32, -3.02%, t -2.07 | 11, +1.08%, t 0.48 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 281 games, slope 0.08 (t 2.4), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 281 games, slope 0.27 (t 5.1), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 281 games, slope 0.15 (t 3.0), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 20 |
| v1 | 24h | live | ok | 244 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 41 |
| v2 | 12h | live | ok | 233 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 20 |
| v2 | 24h | live | ok | 244 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
