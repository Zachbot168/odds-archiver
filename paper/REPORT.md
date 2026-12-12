# Paper trading report, NCAA women's basketball

Updated 2026-12-12 19:00 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 106 | 83 | $8,108 | $116 | +1.4% | -3.00% | -2.61 | 40% | -3.00% | 27% of 92 | interim |
| GAP24-K@v1 | 56 | 44 | $4,400 | $-206 | -4.7% | -4.69% | -3.24 | 35% | -4.69% | 21% of 47 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 93 | 78 | $7,333 | $191 | +2.6% | -3.30% | -2.76 | 39% | -3.30% | 26% of 81 | interim |
| LG24-K@v2 | 40 | 32 | $3,200 | $382 | +11.9% | -2.46% | -1.36 | 52% | -2.46% | 21% of 34 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 40 | 36 | $3,600 | $-236 | -6.6% | -2.31% | -1.61 | 47% | -2.31% | 24% of 34 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 68 | $6,665 | $2,489.99 | $261.13 | +10.5% | +0.15% |
| GAP24-K@v1 | 34 | $3,400 | $1,170.76 | $137.37 | +11.7% | -2.22% |
| R24-K@v2 | 65 | $6,168 | $2,348.07 | $145.61 | +6.2% | -1.06% |
| LG24-K@v2 | 25 | $2,500 | $896.63 | $128.35 | +14.3% | +1.22% |
| LG12-K@v2 | 30 | $3,000 | $1,419.61 | $112.51 | +7.9% | -4.47% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 19, -1.75%, t -0.55 | 63, -3.37%, t -2.93 |
| GAP24-K@v1 | 11, -2.41%, t -0.75 | 32, -5.48%, t -3.41 |
| R24-K@v2 | 19, -1.58%, t -0.52 | 58, -3.87%, t -3.08 |
| LG24-K@v2 | 10, -4.00%, t -0.97 | 21, -1.72%, t -0.91 |
| LG12-K@v2 | 28, -3.41%, t -2.13 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 226 games, slope 0.11 (t 2.5), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 226 games, slope 0.34 (t 5.6), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 226 games, slope 0.21 (t 3.5), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 20 |
| v1 | 24h | live | ok | 232 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 38 |
| v2 | 12h | live | ok | 197 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 20 |
| v2 | 24h | live | ok | 232 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
