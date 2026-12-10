# Paper trading report, NCAA women's basketball

Updated 2026-12-10 01:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 77 | 68 | $6,608 | $-104 | -1.6% | -3.12% | -2.60 | 40% | -3.12% | 25% of 63 | interim |
| GAP24-K@v1 | 40 | 35 | $3,500 | $-172 | -4.9% | -4.26% | -2.64 | 37% | -4.26% | 19% of 31 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 72 | 64 | $6,002 | $324 | +5.4% | -3.14% | -2.55 | 40% | -3.14% | 27% of 60 | interim |
| LG24-K@v2 | 29 | 26 | $2,600 | $599 | +23.0% | -2.00% | -1.05 | 50% | -2.00% | 26% of 23 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 34 | 31 | $3,100 | $-239 | -7.7% | -1.95% | -1.20 | 50% | -1.95% | 21% of 28 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 54 | $5,265 | $1,984.32 | $345.54 | +17.4% | +0.48% |
| GAP24-K@v1 | 26 | $2,600 | $945.96 | $324.77 | +34.3% | +0.59% |
| R24-K@v2 | 51 | $4,899 | $1,707.27 | $232.29 | +13.6% | +0.42% |
| LG24-K@v2 | 20 | $2,000 | $720.11 | $280.48 | +38.9% | +2.52% |
| LG12-K@v2 | 24 | $2,400 | $1,191.19 | $146.55 | +12.3% | -4.57% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 15, -2.68%, t -0.67 | 53, -3.24%, t -3.00 |
| GAP24-K@v1 | 9, -2.07%, t -0.52 | 26, -5.02%, t -2.93 |
| R24-K@v2 | 14, -0.41%, t -0.12 | 49, -3.92%, t -3.22 |
| LG24-K@v2 | 8, -2.88%, t -0.72 | 18, -1.60%, t -0.74 |
| LG12-K@v2 | 23, -3.05%, t -1.68 | 7, +1.69%, t 0.50 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 195 games, slope 0.13 (t 2.5), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 195 games, slope 0.36 (t 5.5), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 195 games, slope 0.21 (t 3.1), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 18 |
| v1 | 24h | live | ok | 169 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 31 |
| v2 | 12h | live | ok | 159 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 18 |
| v2 | 24h | live | ok | 169 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
