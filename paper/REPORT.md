# Paper trading report, NCAA women's basketball

Updated 2026-12-20 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 163 | 154 | $15,075 | $679 | +4.5% | -3.07% | -3.99 | 33% | -3.07% | 29% of 149 | interim |
| GAP24-K@v1 | 93 | 87 | $8,700 | $276 | +3.2% | -4.32% | -4.75 | 27% | -4.32% | 23% of 84 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 139 | 131 | $12,194 | $310 | +2.5% | -3.01% | -3.52 | 34% | -3.01% | 26% of 127 | interim |
| LG24-K@v2 | 59 | 56 | $5,600 | $609 | +10.9% | -1.81% | -1.35 | 43% | -1.81% | 21% of 53 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 63 | 63 | $6,300 | $-615 | -9.8% | -1.84% | -1.80 | 45% | -1.84% | 26% of 57 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 134 | $13,132 | $5,306.78 | $559.46 | +10.5% | -0.92% |
| GAP24-K@v1 | 72 | $7,200 | $2,369.38 | $285.42 | +12.0% | -2.56% |
| R24-K@v2 | 113 | $10,581 | $3,962.69 | $276.28 | +7.0% | -0.59% |
| LG24-K@v2 | 48 | $4,800 | $1,797.51 | $157.52 | +8.8% | +1.64% |
| LG12-K@v2 | 54 | $5,400 | $2,608.94 | $-600.93 | -23.0% | -3.52% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 44, -2.73%, t -1.63 | 104, -3.21%, t -3.82 |
| GAP24-K@v1 | 28, -2.88%, t -1.76 | 53, -5.07%, t -4.67 |
| R24-K@v2 | 40, -1.67%, t -1.02 | 85, -3.65%, t -3.65 |
| LG24-K@v2 | 21, -3.06%, t -1.35 | 33, -1.01%, t -0.61 |
| LG12-K@v2 | 47, -3.15%, t -2.97 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 416 games, slope 0.04 (t 1.9), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 416 games, slope 0.10 (t 2.3), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 416 games, slope 0.05 (t 2.0), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 39 |
| v1 | 24h | live | ok | 384 |
| v1 | 24h | live | stale_ratings | 13 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 74 |
| v2 | 12h | live | ok | 350 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 39 |
| v2 | 24h | live | ok | 384 |
| v2 | 24h | live | stale_ratings | 13 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
