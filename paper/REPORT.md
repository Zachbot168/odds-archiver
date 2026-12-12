# Paper trading report, NCAA women's basketball

Updated 2026-12-12 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 108 | 93 | $9,078 | $253 | +2.8% | -3.19% | -3.08 | 37% | -3.19% | 28% of 94 | interim |
| GAP24-K@v1 | 58 | 49 | $4,900 | $-100 | -2.0% | -4.66% | -3.56 | 31% | -4.66% | 22% of 49 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 93 | 84 | $7,876 | $449 | +5.7% | -3.29% | -2.94 | 37% | -3.29% | 26% of 81 | interim |
| LG24-K@v2 | 40 | 34 | $3,400 | $400 | +11.8% | -2.40% | -1.41 | 48% | -2.40% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 40 | 39 | $3,900 | $72 | +1.8% | -2.14% | -1.59 | 49% | -2.14% | 24% of 34 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 78 | $7,635 | $2,699.54 | $285.99 | +10.6% | +0.07% |
| GAP24-K@v1 | 39 | $3,900 | $1,190.98 | $142.15 | +11.9% | -2.31% |
| R24-K@v2 | 71 | $6,710 | $2,470.50 | $232.58 | +9.4% | -0.95% |
| LG24-K@v2 | 27 | $2,700 | $897.54 | $128.44 | +14.3% | +1.22% |
| LG12-K@v2 | 33 | $3,300 | $1,543.71 | $225.06 | +14.6% | -4.58% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 24, -2.29%, t -0.89 | 68, -3.51%, t -3.24 |
| GAP24-K@v1 | 15, -3.07%, t -1.25 | 33, -5.39%, t -3.45 |
| R24-K@v2 | 22, -1.65%, t -0.64 | 61, -3.88%, t -3.22 |
| LG24-K@v2 | 11, -3.68%, t -0.99 | 22, -1.77%, t -0.98 |
| LG12-K@v2 | 30, -3.35%, t -2.21 | 9, +1.89%, t 0.72 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 248 games, slope 0.08 (t 2.0), price moved toward the model in 51%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 248 games, slope 0.28 (t 4.7), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 248 games, slope 0.16 (t 3.0), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 20 |
| v1 | 24h | live | ok | 241 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 38 |
| v2 | 12h | live | ok | 197 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 20 |
| v2 | 24h | live | ok | 241 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
