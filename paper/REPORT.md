# Paper trading report, NCAA women's basketball

Updated 2026-12-17 03:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 129 | 122 | $11,941 | $723 | +6.1% | -3.16% | -3.63 | 36% | -3.16% | 28% of 115 | interim |
| GAP24-K@v1 | 69 | 65 | $6,500 | $123 | +1.9% | -4.54% | -4.27 | 28% | -4.54% | 23% of 60 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 108 | 102 | $9,606 | $865 | +9.0% | -3.12% | -3.22 | 37% | -3.12% | 25% of 96 | interim |
| LG24-K@v2 | 45 | 44 | $4,400 | $820 | +18.6% | -2.25% | -1.62 | 44% | -2.25% | 23% of 39 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 49 | 49 | $4,900 | $18 | +0.4% | -2.11% | -1.86 | 46% | -2.11% | 23% of 43 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 107 | $10,498 | $4,070.90 | $520.63 | +12.8% | -0.93% |
| GAP24-K@v1 | 55 | $5,500 | $1,829.89 | $211.30 | +11.5% | -2.64% |
| R24-K@v2 | 89 | $8,441 | $3,076.08 | $370.66 | +12.0% | -0.88% |
| LG24-K@v2 | 37 | $3,700 | $1,198.61 | $141.54 | +11.8% | +0.97% |
| LG12-K@v2 | 42 | $4,200 | $1,880.60 | $-80.83 | -4.3% | -4.40% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 31, -2.28%, t -1.01 | 90, -3.46%, t -3.92 |
| GAP24-K@v1 | 18, -2.52%, t -1.16 | 46, -5.33%, t -4.41 |
| R24-K@v2 | 28, -0.77%, t -0.36 | 73, -4.02%, t -3.83 |
| LG24-K@v2 | 14, -2.85%, t -0.93 | 29, -1.96%, t -1.33 |
| LG12-K@v2 | 37, -3.05%, t -2.38 | 11, +1.08%, t 0.48 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 323 games, slope 0.08 (t 2.6), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 323 games, slope 0.24 (t 5.2), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 323 games, slope 0.14 (t 3.2), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 29 |
| v1 | 24h | live | ok | 285 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 52 |
| v2 | 12h | live | ok | 265 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 29 |
| v2 | 24h | live | ok | 285 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
