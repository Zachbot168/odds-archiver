# Paper trading report, NCAA women's basketball

Updated 2026-12-09 07:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 73 | 67 | $6,508 | $-169 | -2.6% | -3.08% | -2.54 | 40% | -3.08% | 25% of 59 | interim |
| GAP24-K@v1 | 38 | 34 | $3,400 | $-237 | -7.0% | -4.23% | -2.55 | 38% | -4.23% | 21% of 29 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 69 | 62 | $5,864 | $297 | +5.1% | -3.11% | -2.49 | 40% | -3.11% | 25% of 57 | interim |
| LG24-K@v2 | 28 | 26 | $2,600 | $599 | +23.0% | -2.00% | -1.05 | 50% | -2.00% | 23% of 22 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 30 | 30 | $3,000 | $-139 | -4.6% | -1.95% | -1.20 | 50% | -1.95% | 21% of 24 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 53 | $5,165 | $1,983.10 | $344.75 | +17.4% | +0.49% |
| GAP24-K@v1 | 25 | $2,500 | $944.75 | $323.98 | +34.3% | +0.60% |
| R24-K@v2 | 50 | $4,799 | $1,706.05 | $231.50 | +13.6% | +0.42% |
| LG24-K@v2 | 20 | $2,000 | $720.11 | $280.48 | +38.9% | +2.52% |
| LG12-K@v2 | 24 | $2,400 | $1,191.19 | $146.55 | +12.3% | -4.57% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 15, -2.68%, t -0.67 | 52, -3.20%, t -2.91 |
| GAP24-K@v1 | 9, -2.07%, t -0.52 | 25, -5.01%, t -2.81 |
| R24-K@v2 | 14, -0.41%, t -0.12 | 48, -3.89%, t -3.14 |
| LG24-K@v2 | 8, -2.88%, t -0.72 | 18, -1.60%, t -0.74 |
| LG12-K@v2 | 23, -3.05%, t -1.68 | 7, +1.69%, t 0.50 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 191 games, slope 0.14 (t 2.7), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 191 games, slope 0.38 (t 5.8), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 191 games, slope 0.23 (t 3.6), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 15 |
| v1 | 24h | live | ok | 164 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 26 |
| v2 | 12h | live | ok | 147 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 15 |
| v2 | 24h | live | ok | 164 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
