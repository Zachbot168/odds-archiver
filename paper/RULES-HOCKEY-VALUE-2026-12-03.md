# Hockey value paper trading rules (fixed 2026-12-03, before the first live bet)

Backtest: algobet-claude `ncaam-model/FINDINGS.md`, Test B (European hockey Sep 10 - Nov 30 2026,
DraftKings + BetRivers vs Pinnacle, 260 bets, CLV +4.3% t 6.4, ROI +12.3% t 1.1). Code:
`paper/hockey_value.py`, run every 30 minutes inside the archive-odds workflow.

- Leagues: SHL and Liiga (the two hockey leagues the free Odds API tier carries with Pinnacle).
- Checks: 6 h, 2 h and 30 min before start. The backtest's 12 h check is dropped to save the
  shared free Odds API credits (it was also the weakest check in the backtest).
- Fair price: Pinnacle's 2-way price (incl. OT), margin removed multiplicatively.
- Bet: the FIRST check where a venue's price on either side gives price x fair - 1 >= 2%
  (Kalshi price after its 0.07 P (1-P) taker fee). One bet per game per venue. Flat 1 unit.
- Venues logged: DraftKings, FanDuel, BetMGM, theScore Bet, BetRivers, Hard Rock, Kalshi, Novig,
  ProphetX. **Primary group (the verdict): DraftKings + BetRivers**, as in the backtest.
- Closing price: the latest Pinnacle price seen before start (our 30-min check or a later
  archiver capture). Bets placed at the 30-min check usually have no later price, so they
  count for ROI only.
- Results: Kalshi settlements (2-way incl. OT, same market).
- Verdict at 150 settled primary bets: PASS needs mean CLV > 0 with t > 2 and ROI > 0.
  Expect about 2 to 3 months in season. No real money before January 20 2027 regardless.
- Budget guard: the script never spends the shared key below 80 credits and at most
  12 credits a day; it reuses an archiver snapshot from the last 20 minutes when there is one.
