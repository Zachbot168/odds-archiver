# Paper trading report, NCAA women's basketball

Updated 2026-12-10 19:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 79 | 74 | $7,208 | $344 | +4.8% | -3.30% | -2.90 | 39% | -3.30% | 26% of 65 | interim |
| GAP24-K@v1 | 42 | 39 | $3,900 | $-119 | -3.0% | -4.28% | -2.92 | 36% | -4.28% | 21% of 33 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 74 | 70 | $6,602 | $585 | +8.9% | -3.30% | -2.91 | 39% | -3.30% | 27% of 62 | interim |
| LG24-K@v2 | 30 | 28 | $2,800 | $592 | +21.1% | -2.17% | -1.22 | 50% | -2.17% | 25% of 24 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 34 | 34 | $3,400 | $-226 | -6.6% | -1.95% | -1.36 | 47% | -1.95% | 21% of 28 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 60 | $5,865 | $2,098.54 | $517.18 | +24.6% | +0.72% |
| GAP24-K@v1 | 30 | $3,000 | $958.05 | $325.68 | +34.0% | +0.54% |
| R24-K@v2 | 58 | $5,537 | $1,920.15 | $440.12 | +22.9% | +0.16% |
| LG24-K@v2 | 22 | $2,200 | $723.41 | $279.17 | +38.6% | +2.48% |
| LG12-K@v2 | 28 | $2,800 | $1,294.64 | $47.90 | +3.7% | -4.66% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 16, -2.11%, t -0.56 | 58, -3.63%, t -3.48 |
| GAP24-K@v1 | 9, -2.07%, t -0.52 | 30, -4.94%, t -3.27 |
| R24-K@v2 | 16, -0.59%, t -0.18 | 54, -4.10%, t -3.65 |
| LG24-K@v2 | 8, -2.88%, t -0.72 | 20, -1.88%, t -0.95 |
| LG12-K@v2 | 26, -3.02%, t -1.87 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 210 games, slope 0.12 (t 2.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 210 games, slope 0.36 (t 5.6), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 210 games, slope 0.20 (t 3.0), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 18 |
| v1 | 24h | live | ok | 171 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 33 |
| v2 | 12h | live | ok | 165 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 18 |
| v2 | 24h | live | ok | 171 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
