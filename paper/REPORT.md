# Paper trading report, NCAA women's basketball

Updated 2026-12-06 15:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 63 | 51 | $4,908 | $-274 | -5.6% | -1.56% | -1.23 | 43% | -1.56% | 27% of 49 | interim |
| GAP24-K@v1 | 32 | 25 | $2,500 | $-190 | -7.6% | -2.62% | -1.39 | 44% | -2.62% | 22% of 23 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 57 | 47 | $4,394 | $-26 | -0.6% | -2.41% | -1.63 | 43% | -2.41% | 22% of 45 | interim |
| LG24-K@v2 | 25 | 19 | $1,900 | $280 | +14.7% | -0.93% | -0.43 | 53% | -0.93% | 26% of 19 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 29 | 23 | $2,300 | $-461 | -20.0% | -0.62% | -0.41 | 52% | -0.62% | 22% of 23 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 37 | $3,565 | $1,557.61 | $239.96 | +15.4% | +1.91% |
| GAP24-K@v1 | 16 | $1,600 | $592.69 | $201.05 | +33.9% | +4.18% |
| R24-K@v2 | 35 | $3,328 | $1,200.41 | $37.39 | +3.1% | +2.42% |
| LG24-K@v2 | 13 | $1,300 | $464.39 | $146.65 | +31.6% | +5.86% |
| LG12-K@v2 | 17 | $1,700 | $686.76 | $-136.29 | -19.8% | -1.41% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 10, +1.50%, t 0.37 | 41, -2.31%, t -1.86 |
| GAP24-K@v1 | 6, +1.34%, t 0.34 | 19, -3.87%, t -1.82 |
| R24-K@v2 | 9, +1.33%, t 0.29 | 38, -3.30%, t -2.25 |
| LG24-K@v2 | 5, -1.25%, t -0.35 | 14, -0.81%, t -0.30 |
| LG12-K@v2 | 17, -1.29%, t -0.82 | 6, +1.27%, t 0.32 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 140 games, slope 0.16 (t 2.5), price moved toward the model in 57%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 140 games, slope 0.38 (t 5.5), price moved toward the model in 59%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 140 games, slope 0.28 (t 3.8), price moved toward the model in 59%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 12 |
| v1 | 24h | live | ok | 130 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 22 |
| v2 | 12h | live | ok | 130 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 12 |
| v2 | 24h | live | ok | 130 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
