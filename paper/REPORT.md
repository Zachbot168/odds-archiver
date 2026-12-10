# Paper trading report, NCAA women's basketball

Updated 2026-12-10 09:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 77 | 73 | $7,108 | $304 | +4.3% | -3.23% | -2.80 | 40% | -3.23% | 25% of 63 | interim |
| GAP24-K@v1 | 40 | 38 | $3,800 | $-159 | -4.2% | -4.17% | -2.78 | 37% | -4.17% | 19% of 31 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 72 | 69 | $6,502 | $545 | +8.4% | -3.23% | -2.81 | 39% | -3.23% | 27% of 60 | interim |
| LG24-K@v2 | 29 | 28 | $2,800 | $592 | +21.1% | -2.17% | -1.22 | 50% | -2.17% | 26% of 23 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 34 | 34 | $3,400 | $-226 | -6.6% | -1.95% | -1.36 | 47% | -1.95% | 21% of 28 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 59 | $5,765 | $2,096.40 | $516.33 | +24.6% | +0.73% |
| GAP24-K@v1 | 29 | $2,900 | $955.91 | $324.82 | +34.0% | +0.56% |
| R24-K@v2 | 57 | $5,437 | $1,918.01 | $439.27 | +22.9% | +0.17% |
| LG24-K@v2 | 22 | $2,200 | $723.41 | $279.17 | +38.6% | +2.48% |
| LG12-K@v2 | 28 | $2,800 | $1,294.64 | $47.90 | +3.7% | -4.66% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 16, -2.11%, t -0.56 | 57, -3.55%, t -3.35 |
| GAP24-K@v1 | 9, -2.07%, t -0.52 | 29, -4.83%, t -3.10 |
| R24-K@v2 | 16, -0.59%, t -0.18 | 53, -4.02%, t -3.52 |
| LG24-K@v2 | 8, -2.88%, t -0.72 | 20, -1.88%, t -0.95 |
| LG12-K@v2 | 26, -3.02%, t -1.87 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 209 games, slope 0.12 (t 2.4), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 209 games, slope 0.35 (t 5.3), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 209 games, slope 0.19 (t 2.9), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 18 |
| v1 | 24h | live | ok | 169 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 31 |
| v2 | 12h | live | ok | 162 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 18 |
| v2 | 24h | live | ok | 169 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
