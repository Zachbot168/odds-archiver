# Paper trading report, NCAA women's basketball

Updated 2026-12-11 01:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 82 | 76 | $7,408 | $368 | +5.0% | -3.15% | -2.77 | 40% | -3.15% | 26% of 68 | interim |
| GAP24-K@v1 | 43 | 40 | $4,000 | $5 | +0.1% | -4.28% | -2.92 | 36% | -4.28% | 24% of 34 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 76 | 72 | $6,802 | $385 | +5.7% | -3.13% | -2.77 | 39% | -3.13% | 27% of 64 | interim |
| LG24-K@v2 | 30 | 29 | $2,900 | $492 | +17.0% | -1.80% | -1.03 | 52% | -1.80% | 25% of 24 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 34 | 34 | $3,400 | $-226 | -6.6% | -1.95% | -1.36 | 47% | -1.95% | 21% of 28 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 61 | $5,965 | $2,198.54 | $417.18 | +19.0% | +1.07% |
| GAP24-K@v1 | 30 | $3,000 | $958.05 | $325.68 | +34.0% | +0.54% |
| R24-K@v2 | 59 | $5,637 | $2,020.15 | $340.12 | +16.8% | +0.57% |
| LG24-K@v2 | 23 | $2,300 | $823.41 | $179.17 | +21.8% | +3.21% |
| LG12-K@v2 | 28 | $2,800 | $1,294.64 | $47.90 | +3.7% | -4.66% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 17, -1.49%, t -0.42 | 58, -3.63%, t -3.48 |
| GAP24-K@v1 | 9, -2.07%, t -0.52 | 30, -4.94%, t -3.27 |
| R24-K@v2 | 17, -0.05%, t -0.02 | 54, -4.10%, t -3.65 |
| LG24-K@v2 | 9, -1.62%, t -0.43 | 20, -1.88%, t -0.95 |
| LG12-K@v2 | 26, -3.02%, t -1.87 | 8, +1.54%, t 0.52 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 212 games, slope 0.11 (t 2.3), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 212 games, slope 0.36 (t 5.6), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 212 games, slope 0.21 (t 3.1), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 18 |
| v1 | 24h | live | ok | 177 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 33 |
| v2 | 12h | live | ok | 165 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 18 |
| v2 | 24h | live | ok | 177 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
