# Paper trading report, NCAA women's basketball

Updated 2026-12-10 03:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 77 | 73 | $7,108 | $304 | +4.3% | -3.20% | -2.71 | 39% | -3.20% | 25% of 63 | interim |
| GAP24-K@v1 | 40 | 38 | $3,800 | $-159 | -4.2% | -4.16% | -2.65 | 36% | -4.16% | 19% of 31 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 72 | 68 | $6,402 | $503 | +7.9% | -3.09% | -2.60 | 39% | -3.09% | 27% of 60 | interim |
| LG24-K@v2 | 29 | 28 | $2,800 | $592 | +21.1% | -2.00% | -1.05 | 50% | -2.00% | 26% of 23 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 34 | 34 | $3,400 | $-226 | -6.6% | -1.90% | -1.25 | 47% | -1.90% | 21% of 28 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 57 | $5,565 | $2,093.09 | $517.63 | +24.7% | +0.74% |
| GAP24-K@v1 | 27 | $2,700 | $952.60 | $326.13 | +34.2% | +0.58% |
| R24-K@v2 | 54 | $5,137 | $1,814.70 | $398.72 | +22.0% | +0.74% |
| LG24-K@v2 | 20 | $2,000 | $720.11 | $280.48 | +38.9% | +2.52% |
| LG12-K@v2 | 26 | $2,600 | $1,192.57 | $145.97 | +12.2% | -4.56% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 16, -2.11%, t -0.56 | 55, -3.52%, t -3.23 |
| GAP24-K@v1 | 9, -2.07%, t -0.52 | 27, -4.86%, t -2.93 |
| R24-K@v2 | 15, +0.04%, t 0.01 | 51, -4.01%, t -3.40 |
| LG24-K@v2 | 8, -2.88%, t -0.72 | 18, -1.60%, t -0.74 |
| LG12-K@v2 | 25, -2.90%, t -1.73 | 7, +1.69%, t 0.50 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 202 games, slope 0.13 (t 2.5), price moved toward the model in 52%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 202 games, slope 0.36 (t 5.5), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 202 games, slope 0.21 (t 3.1), price moved toward the model in 55%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 18 |
| v1 | 24h | live | ok | 169 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 31 |
| v2 | 12h | live | ok | 160 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 18 |
| v2 | 24h | live | ok | 169 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
