# Paper trading report, NCAA women's basketball

Updated 2026-12-02 02:01 UTC. Rules: [v1](RULES-2026-11-30.md), [v2](RULES-2026-11-30-v2.md). Paper bankroll $10,000 per rule, not compounded. Interim numbers are informational; a rule's verdict comes at 150 settled bets or season end.

## Tally per rule

| Rule | Bets | Settled | Staked | Profit | Return | Mean CLV (after fees) | t | Beat close | CLV vs Kalshi close | Fillable at ask | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R24-K@v1 | 9 | 4 | $400 | $-72 | -18.1% | -9.56% | -1.43 | 33% | -9.56% | 17% of 6 | interim |
| GAP24-K@v1 | 6 | 4 | $400 | $-72 | -18.1% | -9.56% | -1.43 | 33% | -9.56% | 0% of 3 | interim |
| R24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| GAP24-N@v1 | 0 | 0 | | | | | | | | | waiting |
| R24-K@v2 | 8 | 4 | $400 | $-72 | -18.1% | -9.56% | -1.43 | 33% | -9.56% | 0% of 5 | interim |
| LG24-K@v2 | 3 | 1 | $100 | $93 | +93.2% | +3.38% |  | 100% | +3.38% | 0% of 2 | interim |
| R24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG24-N@v2 | 0 | 0 | | | | | | | | | waiting |
| LG12-K@v2 | 1 | 1 | $100 | $-100 | -100.0% | -12.99% |  | 0% | -12.99% |  | interim |

## Kalshi rules split by spread at the decision (tight = 2 cents or less)

| Rule | Tight: bets, CLV, t | Wide: bets, CLV, t |
|---|---|---|
| R24-K@v1 | 0 | 3, -9.56%, t -1.43 |
| GAP24-K@v1 | 0 | 3, -9.56%, t -1.43 |
| R24-K@v2 | 0 | 3, -9.56%, t -1.43 |
| LG24-K@v2 | 0 | 1 |
| LG12-K@v2 | 1 | 0 |

## Is the market still moving toward the model? (all target games with a Kalshi quote at the decision point)

- v1 at 24h: 7 games so far (need 10).
- v2 at 24h: 7 games so far (need 10).
- v2 at 12h: 7 games so far (need 10).

## Decisions logged

| Model | Hours | Source | Status | Games |
|---|---|---|---|---|
| v1 | 24h | history | ok | 7 |
| v1 | 24h | live | no_valid_quote | 1 |
| v1 | 24h | live | ok | 13 |
| v2 | 12h | history | ok | 7 |
| v2 | 24h | history | ok | 7 |
| v2 | 24h | live | no_valid_quote | 1 |
| v2 | 24h | live | ok | 13 |

Columns and method: `paper/README.md`. Raw logs: `paper/log/`.
