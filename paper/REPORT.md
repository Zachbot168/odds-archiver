# Paper trading report, NCAA women's basketball

Updated 2026-12-15 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 121 | 112 | $10,955 | $316 | +2.9% | -2.76% | -3.08 | 38% | -2.76% | 26% of 107 | interim |
| GAP24-K@v1 | 64 | 60 | $6,000 | $-69 | -1.2% | -4.20% | -3.80 | 30% | -4.20% | 20% of 55 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 101 | 95 | $8,937 | $704 | +7.9% | -3.11% | -3.11 | 36% | -3.11% | 24% of 89 | interim |
| LG24-K@v2 | 43 | 41 | $4,100 | $642 | +15.7% | -1.93% | -1.35 | 46% | -1.93% | 19% of 37 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 47 | 45 | $4,500 | $-51 | -1.1% | -2.01% | -1.68 | 47% | -2.01% | 24% of 41 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 98 | $9,612 | $3,639.52 | $281.40 | +7.7% | +0.07% |
| GAP24-K@v1 | 51 | $5,100 | $1,696.05 | $138.83 | +8.2% | -2.25% |
| R24-K@v2 | 83 | $7,872 | $2,917.24 | $358.75 | +12.3% | -1.02% |
| LG24-K@v2 | 35 | $3,500 | $1,168.15 | $170.00 | +14.6% | +1.36% |
| LG12-K@v2 | 39 | $3,900 | $1,690.88 | $100.89 | +6.0% | -4.52% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 28, -1.43%, t -0.63 | 84, -3.20%, t -3.47 |
| GAP24-K@v1 | 17, -2.49%, t -1.08 | 43, -4.88%, t -3.91 |
| R24-K@v2 | 24, -1.36%, t -0.56 | 71, -3.69%, t -3.51 |
| LG24-K@v2 | 13, -2.83%, t -0.85 | 28, -1.51%, t -1.04 |
| LG12-K@v2 | 34, -3.01%, t -2.18 | 11, +1.08%, t 0.48 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 298 games, slope 0.08 (t 2.4), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 298 games, slope 0.25 (t 4.9), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 298 games, slope 0.14 (t 2.9), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 27 |
| v1 | 24h | live | ok | 270 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 47 |
| v2 | 12h | live | ok | 246 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 27 |
| v2 | 24h | live | ok | 270 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
