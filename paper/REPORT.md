# Paper trading report, NCAA women's basketball

Updated 2026-12-11 21:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 94 | 79 | $7,708 | $257 | +3.3% | -3.38% | -3.00 | 41% | -3.38% | 26% of 80 | interim |
| GAP24-K@v1 | 49 | 42 | $4,200 | $-6 | -0.1% | -4.73% | -3.20 | 36% | -4.73% | 20% of 40 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 84 | 74 | $7,002 | $374 | +5.3% | -3.42% | -3.01 | 39% | -3.42% | 25% of 72 | interim |
| LG24-K@v2 | 34 | 30 | $3,000 | $582 | +19.4% | -1.69% | -1.00 | 53% | -1.69% | 21% of 28 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 36 | 36 | $3,600 | $-236 | -6.6% | -2.31% | -1.61 | 47% | -2.31% | 23% of 30 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 65 | $6,365 | $2,335.30 | $304.82 | +13.1% | -0.20% |
| GAP24-K@v1 | 33 | $3,300 | $1,070.76 | $237.37 | +22.2% | -2.16% |
| R24-K@v2 | 62 | $5,937 | $2,231.97 | $150.71 | +6.8% | -0.91% |
| LG24-K@v2 | 24 | $2,400 | $835.23 | $189.76 | +22.7% | +3.18% |
| LG12-K@v2 | 30 | $3,000 | $1,419.61 | $112.51 | +7.9% | -4.47% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 18, -1.68%, t -0.50 | 61, -3.88%, t -3.60 |
| GAP24-K@v1 | 10, -2.36%, t -0.66 | 32, -5.48%, t -3.41 |
| R24-K@v2 | 18, -0.26%, t -0.09 | 56, -4.44%, t -3.79 |
| LG24-K@v2 | 9, -1.62%, t -0.43 | 21, -1.72%, t -0.91 |
| LG12-K@v2 | 28, -3.41%, t -2.13 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 219 games, slope 0.11 (t 2.4), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 219 games, slope 0.34 (t 5.6), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 219 games, slope 0.20 (t 3.2), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 19 |
| v1 | 24h | live | ok | 204 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 34 |
| v2 | 12h | live | ok | 173 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 19 |
| v2 | 24h | live | ok | 204 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
