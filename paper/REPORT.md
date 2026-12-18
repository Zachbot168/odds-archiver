# Paper trading report, NCAA women's basketball

Updated 2026-12-18 01:38 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 133 | 126 | $12,308 | $816 | +6.6% | -3.05% | -3.57 | 36% | -3.05% | 29% of 119 | interim |
| GAP24-K@v1 | 71 | 67 | $6,700 | $263 | +3.9% | -4.34% | -4.06 | 29% | -4.34% | 24% of 62 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 112 | 105 | $9,851 | $782 | +7.9% | -3.06% | -3.20 | 37% | -3.06% | 27% of 100 | interim |
| LG24-K@v2 | 46 | 44 | $4,400 | $820 | +18.6% | -2.00% | -1.45 | 45% | -2.00% | 22% of 40 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 50 | 49 | $4,900 | $18 | +0.4% | -1.95% | -1.74 | 47% | -1.95% | 25% of 44 | interim |

## Kalshi rules with the stake capped at the size shown at the ask (live decisions only)

Stake = min(rule stake, contracts shown at the ask x cost). History-rebuilt decisions have no depth and are left out. Informational: the rules and the tally above are unchanged.

| Rule | Live bets settled | Full staked | Capped staked | Capped profit | Capped return | CLV, dollar-weighted (capped) |
|---|---|---|---|---|---|---|
| R24-K@v1 | 110 | $10,765 | $4,274.49 | $659.34 | +15.4% | -0.74% |
| GAP24-K@v1 | 56 | $5,600 | $1,929.89 | $409.60 | +21.2% | -2.05% |
| R24-K@v2 | 91 | $8,638 | $3,176.69 | $568.35 | +17.9% | -0.58% |
| LG24-K@v2 | 38 | $3,800 | $1,298.61 | $339.84 | +26.2% | +1.58% |
| LG12-K@v2 | 43 | $4,300 | $1,882.67 | $-76.90 | -4.1% | -4.39% |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 32, -2.30%, t -1.06 | 92, -3.31%, t -3.78 |
| GAP24-K@v1 | 18, -2.52%, t -1.16 | 47, -5.03%, t -4.12 |
| R24-K@v2 | 29, -1.08%, t -0.52 | 74, -3.84%, t -3.67 |
| LG24-K@v2 | 14, -2.85%, t -0.93 | 30, -1.60%, t -1.09 |
| LG12-K@v2 | 37, -3.05%, t -2.38 | 12, +1.46%, t 0.70 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 330 games, slope 0.10 (t 3.0), price moved toward the model in 54%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 24h: 330 games, slope 0.28 (t 5.6), price moved toward the model in 56%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.
- v2 at 12h: 330 games, slope 0.15 (t 3.7), price moved toward the model in 53%. Last season (v1): 0.40 (Nov-Jan) and 0.70 (Feb-Apr) at 24 hours.

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 38 |
| v1 | 24h | live | no_valid_quote | 30 |
| v1 | 24h | live | ok | 300 |
| v1 | 24h | live | stale_ratings | 2 |
| v2 | 12h | history | ok | 27 |
| v2 | 12h | live | no_valid_quote | 55 |
| v2 | 12h | live | ok | 272 |
| v2 | 24h | history | ok | 38 |
| v2 | 24h | live | no_valid_quote | 30 |
| v2 | 24h | live | ok | 300 |
| v2 | 24h | live | stale_ratings | 2 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
