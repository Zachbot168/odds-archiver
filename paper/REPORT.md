# Paper trading report, NCAA women's basketball

Updated 2026-12-05 23:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 63 | 42 | $4,008 | $-725 | -18.1% | -0.39% | -0.28 | 49% | -0.39% | 27% of 49 | interim |
| GAP24-K@v1 | 32 | 21 | $2,100 | $-465 | -22.2% | -0.89% | -0.46 | 52% | -0.89% | 22% of 23 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 57 | 41 | $3,794 | $-374 | -9.9% | -1.64% | -1.01 | 48% | -1.64% | 22% of 45 | interim |
| LG24-K@v2 | 25 | 15 | $1,500 | $5 | +0.4% | +1.95% | 0.98 | 67% | +1.95% | 26% of 19 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 23 | 19 | $1,900 | $-487 | -25.6% | +0.31% | 0.20 | 58% | +0.31% | 12% of 17 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 27 | $2,565 | $1,150.67 | $93.50 | +8.1% | +3.15% |
| GAP24-K@v1 | 12 | $1,200 | $478.27 | $44.54 | +9.3% | +5.76% |
| R24-K@v2 | 28 | $2,628 | $967.47 | $-49.85 | -5.2% | +3.52% |
| LG24-K@v2 | 9 | $900 | $349.98 | $-9.85 | -2.8% | +8.57% |
| LG12-K@v2 | 13 | $1,300 | $505.52 | $-60.05 | -11.9% | -0.94% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 8, +3.81%, t 0.83 | 33, -1.41%, t -1.04 |
| GAP24-K@v1 | 4, +5.88%, t 2.03 | 17, -2.48%, t -1.17 |
| R24-K@v2 | 7, +3.93%, t 0.73 | 33, -2.82%, t -1.78 |
| LG24-K@v2 | 3, +3.08%, t 2.96 | 12, +1.67%, t 0.67 |
| LG12-K@v2 | 13, -0.13%, t -0.09 | 6, +1.27%, t 0.32 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 120 games, slope 0.18 (t 2.6), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 120 games, slope 0.43 (t 5.5), price moved toward the model in 58%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 120 games, slope 0.31 (t 3.7), price moved toward the model in 57%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 12 |
| v1 | 24h | live | ok | 129 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 18 |
| v2 | 12h | live | ok | 98 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 12 |
| v2 | 24h | live | ok | 129 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
