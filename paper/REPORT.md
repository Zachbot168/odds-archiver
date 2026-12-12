# Paper trading report, NCAA women's basketball

Updated 2026-12-12 21:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 108 | 87 | $8,508 | $130 | +1.5% | -2.89% | -2.58 | 40% | -2.89% | 28% of 94 | interim |
| GAP24-K@v1 | 58 | 46 | $4,600 | $-171 | -3.7% | -4.60% | -3.24 | 34% | -4.60% | 22% of 49 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 93 | 81 | $7,576 | $362 | +4.8% | -3.19% | -2.72 | 39% | -3.19% | 26% of 81 | interim |
| LG24-K@v2 | 40 | 32 | $3,200 | $382 | +11.9% | -2.40% | -1.37 | 50% | -2.40% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 40 | 38 | $3,800 | $-5 | -0.1% | -2.16% | -1.54 | 49% | -2.16% | 24% of 34 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 70 | $6,865 | $2,590.44 | $340.09 | +13.1% | +0.27% |
| GAP24-K@v1 | 35 | $3,500 | $1,171.21 | $136.92 | +11.7% | -2.22% |
| R24-K@v2 | 67 | $6,368 | $2,448.51 | $224.57 | +9.2% | -0.88% |
| LG24-K@v2 | 26 | $2,600 | $897.08 | $127.90 | +14.3% | +1.22% |
| LG12-K@v2 | 31 | $3,100 | $1,420.17 | $112.95 | +8.0% | -4.47% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 20, -1.68%, t -0.55 | 64, -3.27%, t -2.87 |
| GAP24-K@v1 | 12, -2.25%, t -0.76 | 32, -5.48%, t -3.41 |
| R24-K@v2 | 20, -1.53%, t -0.53 | 59, -3.75%, t -3.03 |
| LG24-K@v2 | 11, -3.68%, t -0.99 | 21, -1.72%, t -0.91 |
| LG12-K@v2 | 29, -3.18%, t -2.04 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 230 games, slope 0.11 (t 2.5), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 230 games, slope 0.33 (t 5.5), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 230 games, slope 0.20 (t 3.5), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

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
