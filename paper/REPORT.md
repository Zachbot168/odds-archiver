# Paper trading report, NCAA women's basketball

Updated 2026-12-31 23:48 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 202 | 195 | $19,121 | $-41 | -0.2% | -3.54% | -5.68 | 29% | -3.54% | 29% of 188 | FAIL |
| GAP24-K@v1 | 114 | 109 | $10,900 | $239 | +2.2% | -4.68% | -6.44 | 23% | -4.68% | 25% of 105 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 168 | 162 | $15,133 | $-181 | -1.2% | -3.75% | -5.31 | 28% | -3.75% | 27% of 156 | FAIL |
| LG24-K@v2 | 71 | 68 | $6,800 | $650 | +9.6% | -2.81% | -2.50 | 34% | -2.81% | 23% of 65 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 77 | 76 | $7,600 | $-1,117 | -14.7% | -2.27% | -2.66 | 39% | -2.27% | 24% of 71 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 175 | $17,180 | $7,315.84 | $14.22 | +0.2% | -2.46% |
| GAP24-K@v1 | 97 | $9,700 | $3,585.15 | $145.28 | +4.1% | -4.10% |
| R24-K@v2 | 146 | $13,720 | $5,598.13 | $-50.30 | -0.9% | -2.64% |
| LG24-K@v2 | 61 | $6,100 | $2,398.07 | $170.44 | +7.1% | -0.54% |
| LG12-K@v2 | 68 | $6,800 | $3,128.11 | $-573.72 | -18.3% | -3.81% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 69, -3.22%, t -2.93 | 120, -3.72%, t -4.93 |
| GAP24-K@v1 | 44, -3.66%, t -3.35 | 62, -5.41%, t -5.59 |
| R24-K@v2 | 61, -2.94%, t -2.57 | 97, -4.26%, t -4.73 |
| LG24-K@v2 | 31, -4.11%, t -2.60 | 36, -1.69%, t -1.07 |
| LG12-K@v2 | 61, -3.37%, t -3.98 | 13, +2.87%, t 1.20 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 551 games, slope 0.02 (t 1.4), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 551 games, slope 0.07 (t 2.4), price moved toward the model in 48%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 551 games, slope 0.04 (t 2.1), price moved toward the model in 46%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 39 |
| v1 | 24h | live | no_valid_quote | 57 |
| v1 | 24h | live | ok | 500 |
| v1 | 24h | live | stale_ratings | 14 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 111 |
| v2 | 12h | live | ok | 459 |
| v2 | 24h | history | ok | 39 |
| v2 | 24h | live | no_valid_quote | 57 |
| v2 | 24h | live | ok | 500 |
| v2 | 24h | live | stale_ratings | 14 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
