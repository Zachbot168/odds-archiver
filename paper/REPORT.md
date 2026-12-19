# Paper trading report, NCAA women's basketball

Updated 2026-12-19 08:15 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 150 | 134 | $13,108 | $753 | +5.7% | -3.18% | -3.90 | 35% | -3.18% | 29% of 136 | interim |
| GAP24-K@v1 | 84 | 72 | $7,200 | $374 | +5.2% | -4.43% | -4.31 | 29% | -4.43% | 21% of 75 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 128 | 113 | $10,562 | $748 | +7.1% | -3.22% | -3.55 | 35% | -3.22% | 25% of 116 | interim |
| LG24-K@v2 | 55 | 47 | $4,700 | $725 | +15.4% | -2.32% | -1.73 | 43% | -2.32% | 22% of 49 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 61 | 51 | $5,100 | $-182 | -3.6% | -2.04% | -1.85 | 46% | -2.04% | 27% of 55 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 117 | $11,465 | $4,604.63 | $459.47 | +10.0% | -1.09% |
| GAP24-K@v1 | 60 | $6,000 | $2,036.55 | $306.94 | +15.1% | -2.32% |
| R24-K@v2 | 98 | $9,249 | $3,496.35 | $378.94 | +10.8% | -1.03% |
| LG24-K@v2 | 40 | $4,000 | $1,399.59 | $240.87 | +17.2% | +0.90% |
| LG12-K@v2 | 44 | $4,400 | $1,982.67 | $-176.90 | -8.9% | -4.50% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 35, -2.56%, t -1.26 | 96, -3.40%, t -4.05 |
| GAP24-K@v1 | 21, -2.93%, t -1.48 | 48, -5.09%, t -4.25 |
| R24-K@v2 | 32, -1.48%, t -0.76 | 78, -3.93%, t -3.95 |
| LG24-K@v2 | 15, -3.38%, t -1.16 | 31, -1.80%, t -1.26 |
| LG12-K@v2 | 38, -3.15%, t -2.52 | 12, +1.46%, t 0.70 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 353 games, slope 0.09 (t 2.7), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 353 games, slope 0.25 (t 5.2), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 353 games, slope 0.13 (t 3.2), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 37 |
| v1 | 24h | live | ok | 341 |
| v1 | 24h | live | stale_ratings | 7 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 65 |
| v2 | 12h | live | ok | 324 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 37 |
| v2 | 24h | live | ok | 341 |
| v2 | 24h | live | stale_ratings | 7 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
