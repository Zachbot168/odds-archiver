# Pop culture paper trading rules (fixed 2026-12-05, before the first paper bet)

Backtest: algobet-claude `prediction-markets/POPCULTURE.md`, rule PC1 (pre-registered in
`prediction-markets/PREREGISTRATION_POPCULTURE.md`). Rotten Tomatoes, Netflix, Billboard and album-sales
markets, 24 h before close, buy the side priced over 70c: Jul-Nov 2026 holdout +1.6% per $ after fees,
95% range -0.1 to +3.1 on 494 bets, median $455 traded in the prior 24 h. That narrowly FAILED,
so this is a paper test only. Code: `paper/popculture.py`, run every 30 minutes inside the archive-odds workflow.

- Markets: Kalshi series KXRT (Rotten Tomatoes scores) and the eight Netflix top-10 series the backtest
  covered: KXNETFLIXRANKSHOW, KXNETFLIXRANKMOVIE, KXNETFLIXRANKSHOWRUNNERUP, KXNETFLIXRANKMOVIERUNNERUP,
  KXNETFLIXRANKSHOWGLOBAL, KXNETFLIXRANKMOVIEGLOBAL, KXNETFLIXRANKSHOWGLOBAL2, KXNETFLIXRANKMOVIEGLOBAL2.
  (Billboard and album sales were dropped at Zach's request to keep to Rotten Tomatoes and Netflix.)
- When: the first run that finds a market's close 23 to 25 hours away. One decision per market, logged
  whether or not a bet fires.
- Bet: the quote must be two-sided with a spread of 10c or less. If the YES ask is above 70c and at
  most 99c, buy YES at the ask; else if the NO ask (1 - YES bid) is in that band, buy NO. Otherwise no
  bet. The under-20c side is never bought.
- Cost: the ask plus Kalshi's taker fee, 0.07 x P x (1 - P) per contract rounded up to the cent.
- Size: the verdict uses return per $ (flat stakes). Paper dollars: $50 per bet, capped at the size shown
  at the ask, so the P&L shows what could really have been bought.
- Settlement: Kalshi's result, read 2 hours after close.
- Verdict at 300 settled bets (about 3 months): PASS needs the mean return per $ above 0 with the
  95% range (bootstrap over events) above 0, AND a median of $500+ traded in the 24 h before decision.
- No real money before January 20 2027 regardless. Never edit these rules; add a new dated file.
