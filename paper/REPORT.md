# Paper trading report, NCAA women's basketball

Updated 2026-12-20 19:27 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 162 | 150 | $14,675 | $687 | +4.7% | -3.04% | -3.93 | 33% | -3.04% | 28% of 148 | interim |
| GAP24-K@v1 | 92 | 84 | $8,400 | $183 | +2.2% | -4.32% | -4.75 | 27% | -4.32% | 22% of 83 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 138 | 128 | $11,894 | $217 | +1.8% | -3.01% | -3.52 | 34% | -3.01% | 25% of 126 | interim |
| LG24-K@v2 | 59 | 55 | $5,500 | $428 | +7.8% | -1.81% | -1.35 | 43% | -1.81% | 21% of 53 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 63 | 61 | $6,100 | $-689 | -11.3% | -1.84% | -1.80 | 45% | -1.84% | 26% of 57 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 133 | $13,032 | $5,304.61 | $561.62 | +10.6% | -0.91% |
| GAP24-K@v1 | 72 | $7,200 | $2,369.38 | $285.42 | +12.0% | -2.56% |
| R24-K@v2 | 113 | $10,581 | $3,962.69 | $276.28 | +7.0% | -0.59% |
| LG24-K@v2 | 48 | $4,800 | $1,797.51 | $157.52 | +8.8% | +1.64% |
| LG12-K@v2 | 54 | $5,400 | $2,608.94 | $-600.93 | -23.0% | -3.52% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 44, -2.73%, t -1.63 | 103, -3.18%, t -3.74 |
| GAP24-K@v1 | 28, -2.88%, t -1.76 | 53, -5.07%, t -4.67 |
| R24-K@v2 | 40, -1.67%, t -1.02 | 85, -3.65%, t -3.65 |
| LG24-K@v2 | 21, -3.06%, t -1.35 | 33, -1.01%, t -0.61 |
| LG12-K@v2 | 47, -3.15%, t -2.97 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 406 games, slope 0.04 (t 2.0), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 406 games, slope 0.10 (t 2.4), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 406 games, slope 0.05 (t 2.0), price moved toward the model in 50%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 39 |
| v1 | 24h | live | ok | 379 |
| v1 | 24h | live | stale_ratings | 12 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 74 |
| v2 | 12h | live | ok | 350 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 39 |
| v2 | 24h | live | ok | 379 |
| v2 | 24h | live | stale_ratings | 12 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
