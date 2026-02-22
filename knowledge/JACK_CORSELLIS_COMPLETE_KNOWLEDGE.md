# Jack Corsellis Complete Trading Knowledge Base

> **Built from 15+ YouTube video transcripts, including full Blueprint Course series, INMERELO tutorials, ORB tutorials, Trigger Bar setup videos, Risk Management deep-dives, and live trading session analysis.**
> 
> **Last updated:** 2026-02-18  
> **Sources processed:** ~15 key videos out of 294 on channel (prioritized highest-density strategy videos)

---

## Table of Contents
1. [Core Philosophy](#core-philosophy)
2. [Stock Selection Universe (exact filters)](#stock-selection-universe)
3. [Setup 1: Trigger Bar Breakout](#setup-1-trigger-bar-breakout)
4. [Setup 2: INMERELO (Intraday Mean Reversion Long)](#setup-2-inmerelo)
5. [Setup 3: Opening Range Breakout (ORB)](#setup-3-opening-range-breakout)
6. [Setup 4: Shakeout Demand Tail (SDT)](#setup-4-shakeout-demand-tail)
7. [Setup 5: Gap Down Reversal Bar (GDRB)](#setup-5-gap-down-reversal-bar)
8. [Setup 6: High Tight Flag](#setup-6-high-tight-flag)
9. [Entry Rules](#entry-rules)
10. [Stop Loss Rules](#stop-loss-rules)
11. [Exit / Profit Taking Rules](#exit--profit-taking-rules)
12. [Risk Management](#risk-management)
13. [Market Conditions (when to trade vs sit out)](#market-conditions)
14. [RS Line Rules](#rs-line-rules)
15. [Volume Rules](#volume-rules)
16. [Intraday Relative Strength — Jack's Key Concept](#intraday-relative-strength)
17. [ADR% Fuel Tank Concept](#adr-fuel-tank-concept)
18. [Sector & Group Strength](#sector--group-strength)
19. [Fundamentals for Growth Stocks](#fundamentals-for-growth-stocks)
20. [Key Mistakes to Avoid](#key-mistakes-to-avoid)
21. [Daily Routine & Process](#daily-routine--process)
22. [What Ron's Bot Is Missing](#what-rons-bot-is-missing)
23. [Ideas for Multi-Strategy Bot](#ideas-for-multi-strategy-bot)

---

## Core Philosophy

Jack's approach blends the best of **O'Neil, Minervini, Darvas, Livermore, Wyckoff** and modern algo-aware trading. The core idea:

> *"Find stocks with exceptional relative strength, consolidating in a tight base with volume drying up, then ride the breakout with precisely defined risk."*

**Foundational beliefs:**
- Relative strength is the **opinion of the market** — not your opinion, not anyone else's. Never go against it.
- **Relative strength precedes absolute strength.** A stock can stay flat/sideways while showing massive RS — that's the tell.
- US stocks are **70–80% algorithmic** by volume. This creates V-shapes, U-shapes, and intraday algo trends. Adapt to this reality.
- 91% of great breakouts happen when the NASDAQ Composite is **above its monthly 10 EMA**. Get the macro right first.
- The **80/20 rule** dominates: 80% of your profits come from 20% of your trades. You don't know which ones. So you must stay in winners and let them run.
- **Controlling the downside is the #1 most important thing.** Losses work geometrically against you.
- Trading is an acquired SKILL, not knowledge. Activity → Feedback → Corrections/Improvements → repeat 10,000 times.

**Inspired by:**
- Jesse Livermore: *"It was never my thinking that made me money — it was my sitting."*
- Ed Seykota's 5 rules: Cut losses. Ride winners. Keep bets small. Follow the rules. Know when to break rules.
- William O'Neil: Focus on EPS, Sales, Estimates. Buy stocks in powerful phase 2 uptrends.
- Mark Minervini: VCP (Volatility Contraction Pattern). Tight stops. Position yourself beyond possibility of defeat.
- Nicolas Darvas: Darvas Boxes (flat bases). Let stop losses decide exits.

---

## Stock Selection Universe

### The Four Types of Stocks Jack Trades

Jack explicitly categorizes stocks into 4 types, each needing different approach:

| Type | Characteristics | Best Setup |
|------|----------------|-----------|
| **Type 1: Cannonball** | High fundamental quality (EPS/Sales accelerating), big institutions buying, RS at 52-week high, consolidating in VCP near MAs | Trigger Bar, ORB, SDT |
| **Type 2: Momentum Leader** | High ADR% (6%+), chart-driven, can be early-stage, explosive moves | Trigger Bar, INMERELO |
| **Type 3: Mean Reversion** | In an uptrend, pulling back intraday to 6 EMA or daily MAs, offering flush-and-recover opportunity | INMERELO, Gap Down Reversal |
| **Type 4: Sector/Group Leader** | Not necessarily the highest RS but clearly leads its group, benefits from group rotation | Trigger Bar, ORB |

### Exact Stock Filters (Daily Chart)

**REQUIRED criteria (all must pass):**

1. **RS Line at (or near) new 52-week high vs SPY**
   - Use the "Jack Corsellis RS Line" free indicator on TradingView
   - A **blue dot** = new 52-week RS high vs SPY → highest priority signal
   - For tech-heavy stocks: compare vs QQQ
   - For non-tech (healthcare, energy, materials): compare vs SPY
   - "I am only looking at stocks that are showing RS at a 52-week high or ideally above that as they are breaking out"

2. **Price above 10 EMA, 21 EMA, and 50 SMA on daily chart**
   - All three moving averages should be in the correct order (10 > 21 > 50 or at least clustered)
   - **MA Clustering:** 10 EMA, 21 EMA, 50 SMA all within ~2% of each other = very bullish

3. **Volume drying up in the base**
   - Volume should be declining from left to right inside the consolidation
   - Ideally < 50% of 20-day average on the trigger bar
   - "Volume drying up = supply drying up = potential energy building"

4. **ADR% > ~5%**
   - Stocks with < 5% daily range don't move enough to be worth trading
   - Higher ADR% = more fuel/potential for intraday moves

5. **Stock in Phase 2 Uptrend**
   - Price above all key MAs (200 SMA, 150 SMA, 100 SMA, 50 SMA)
   - For INMERELO: stock must be in uptrend on daily, pulling back intraday only

6. **Sector/Group is leading**
   - Nearly 50% of a stock's move depends on sector/group (William O'Neil study)
   - Stock should be from a leading sector (check ETF: XLK, XLE, XLF, etc.)
   - "Leading stocks come from leading sectors — always"

### Relative Strength Universe Construction

> "If you're bullish on a group (e.g., solar, semiconductors, quantum), use relative strength to identify the BEST stock within that group. Don't guess — let the market tell you."

- Compare all stocks in a sector/theme
- Find the one with the strongest RS line (most blue dots at 52-week highs)
- That's your stock. The market is telling you institutional money is flowing there.

**Example:** Enphase Energy vs First Solar (both solar)
- Enphase: RS line at new 52-week highs, blue dots, in uptrend
- First Solar: RS line at 52-week LOWS (red dots), downtrend
- Result: Enphase went up 3,700% vs First Solar's 142% in same period

---

## Setup 1: Trigger Bar Breakout

**This is Jack's PRIMARY setup. The most important one to master.**

### What is a Trigger Bar?

A **trigger bar** is the last 1-2 bars before a breakout where:
- Volume dries up severely (ideally < 50% of 20-day average)
- The price range is **narrow/tight** (not wide)
- The bar often sits right at a key moving average (10 EMA or 21 EMA)
- This signals supply has essentially dried up — sellers are exhausted

> "The trigger bar is the most important bar in the entire setup. It tells you supply has DRIED UP. There's nothing left to sell."

### Exact Criteria

**Daily Chart Requirements (before looking at intraday):**
1. Stock in a base/consolidation pattern (flat top, rising lows preferred)
2. RS line at or near 52-week high vs SPY (blue dot ideally)
3. Price clustered around 10/21/50 MAs (within 2%)
4. Volume declining inside the base from left to right
5. Final 1-2 bars show extreme volume contraction (< 50-60% of 20-day avg)

**The Trigger Bar itself:**
- Narrow range (inside bar preferred — high/low contained within prior bar)
- Very low volume (< 50% of 20-day average = good; < 30% = excellent)
- Close near the high of the bar (bullish character)
- Ideally sitting on or very near 10 EMA or 21 EMA
- Stock "refuses to break" — flat/sideways while market was weak recently

**Volume tiers (scoring the trigger bar):**
| Volume vs 20-day avg | Quality |
|---------------------|---------|
| < 30% | Extreme dry-up — excellent |
| 30-50% | Strong dry-up — good |
| 50-70% | Mild dry-up — acceptable |
| > 70% | Not really a trigger bar |

### Entry

- **Order type:** Buy stop limit (NOT market order)
- **Entry price:** Buy stop above the **trigger bar's HIGH** (+0.01 to +0.25% above)
- **Limit distance:** 0.25%–1.0% above the trigger bar high
  - Tighter limit = smaller stop, lower fill rate
  - Wider limit = higher fill rate, slightly larger stop
- **Timing:** Place order premarket (before 9:30 ET) based on previous day's trigger bar
- If the stock gaps up and opens well above the trigger bar high → assess if still valid
- Jack prefers entries on the break of the trigger bar high; can also enter intraday if it consolidates

### Stop Loss

- **Stop = 1 cent below the trigger bar's LOW**
- NOT the day's low
- NOT the base's low
- Specifically 1 cent (or 1 tick) below that specific trigger bar

> "If price breaks below the trigger bar's low, the setup is DEAD. Supply has come back in. The thesis is over."

### Target / Exit

- Sell 1/3 of position at **2× the initial risk distance** (free roll)
- Ride remainder using **10 EMA / 21 EMA** as trailing stop on daily chart
- Back-to-back daily closes below 10 EMA → sell 1/3 more
- Back-to-back daily closes below 21 EMA → exit remaining position
- If stock goes **climactic** (shoots up fast, extended well above 10 EMA) → trail using daily bar lows (lower of day → lower of day → lower of day)

**Example:**
- Entry: $100 (above trigger bar high)
- Stop: $97 (3 cents below trigger bar low at $97.01)
- Initial risk: $3 (3%)
- Free roll target: $106 (6% = 2× risk)
- Sell 1/3 at $106 → now risk-free on remaining 2/3
- Trail 10 EMA for intermediate trend (average gain: 28.82% per 500-trade study)
- Trail 21 EMA for longer trend (average gain: 42% per 500-trade study)

---

## Setup 2: INMERELO

**INMERELO = INtraday MEan REversion LOng**

> "This is my favorite setup for 2025/2026. The market is dominated by algorithms. Stocks flush, V-reverse, and rip. If you can't trade the flush, you're missing so many of the best opportunities."

### What is INMERELO?

A stock in an uptrend pulls back **intraday** (not daily) to the 5-minute 6 EMA, makes 2+ closes below it, then **reclaims** it with a strong reversal candle. You buy the reclaim, with a tight stop, and ride the algo recovery bounce.

### Why it works

Algorithms dominate (70-80% of volume). They create V-shapes and U-shapes. When a stock in an uptrend flushes intraday to a key EMA, algos kick in and buy. If you can identify this flush + reclaim, you're trading in harmony with institutional algorithms.

### Exact Criteria

**Daily chart requirements (mandatory):**
1. Stock in a **phase 2 uptrend** (above 10 EMA, 21 EMA, 50 SMA on daily)
2. RS line at or near new highs — stock is a leading stock, not a weak one
3. Stock should be a "William O'Neil quality" name (strong EPS/Sales, or at minimum showing RS leadership)

**5-minute chart requirements:**

Step 1 — **Intraday flush:**
- Stock must have at least **2 consecutive 5-minute bar closes BELOW the 5-minute 6 EMA**
- The flush often brings the stock to a key daily MA level (10 EMA, 21 EMA, or 50 SMA)
- Ideally the flush creates a "V" or "U" shape pattern

Step 2 — **The reclaim candle:**
- A 5-minute bar that:
  - Opens at or below the 6 EMA (≤ 40th percentile of bar range from low)
  - Closes **above** the 6 EMA (≥ 70th percentile of bar range from high)
  - Strong bullish body (open in lower 40%, close in upper 70%+ of the bar)
  - Ideally high volume on this reclaim bar

Step 3 — **MACD confirmation:**
- MACD settings: **(6, 20, 9)** — Jack's custom settings (not default 12,26,9)
- MACD line should be turning up or about to turn positive
- "I want it to turn quicker and correlate with the reclaim of the 5-minute 6 EMA"

Step 4 — **Intraday Relative Strength:**
- At the time of the flush, is the stock holding BETTER than SPY or QQQ?
- "The best INMERELOs are stocks that are NOT going down as much as the index during the flush"
- If SPY is making new lows of day but the stock is barely moving → very bullish signal
- After the reclaim, does the stock start moving UP while the index is still flat/down?

### Entry

- Buy stop above the **reclaim bar's HIGH**
- Entry can be as the bar closes above 6 EMA
- Can be taken at the reclaim of 6 EMA itself (more aggressive, before bar close confirmation)

### Stop Loss

- Stop = below the **reclaim bar's LOW** (very tight)
- "I want to be stopped out quickly if wrong — if it resets and re-flushes, the setup is dead"
- Alternatively: below the low of the entire flush leg

### Exit Rules for INMERELO

**Primary exit:** Back-to-back 5-minute bar closes below the 5-minute 6 EMA (or 21 EMA)
- Jack has also used 5-min 21 EMA as trailing exit (whichever keeps you in longer)
- "No back-to-back closes below until near close → ride it"

**Secondary exit (ADR Fuel Tank):**
- Calculate how far the stock has moved from day's low
- When move from day low >= ADR% → "fuel is exhausted"
- At fuel exhaustion + rolling over below 5-min EMA → exit
- "Think of 20-day ADR% as the fuel tank. Once it's empty, the stock can drift."

### INMERELO vs ORB: Key Difference

| Feature | INMERELO | ORB |
|---------|---------|-----|
| Timing | Any time during day | First 5 minutes only |
| Direction | Mean reversion (flush → recover) | Breakout (from open range high) |
| EMA used | 5-min 6 EMA | 5-min 6 EMA (same) |
| MACD needed | Yes (6,20,9) | Not required |
| Stock position | Must be in uptrend, pulling back | Must be strong stock vs index |

---

## Setup 3: Opening Range Breakout (ORB)

### What is ORB?

The first 5-minute candle at market open establishes the "opening range." If the stock breaks ABOVE this range with strength, you buy the breakout.

> "The best ORBs just go. They don't put you under any pressure. They show intraday relative strength vs the index immediately and just rip."

### Exact Criteria

**Pre-market (night before / pre-session):**
1. Stock showed **relative strength on the prior session's daily chart** vs SPY/QQQ
2. RS line at or near new 52-week high
3. Stock is near key daily MAs (10 EMA, 21 EMA) — in a "sweet spot" location
4. Stock gap up or flat vs market (not gapping down)

**Comparing stock to correct index:**
- Tech stocks → compare intraday RS vs **QQQ** (Nasdaq)
- Healthcare, biotech → compare intraday RS vs **SPY** (S&P 500)
- Energy, materials → compare vs **SPY**
- "Keep it apples to apples, oranges to oranges"

**At the open (9:30-9:35 ET):**
1. Watch the **first 5-minute candle** form
2. Note: what is the index (QQQ/SPY) doing during the same 5 minutes?
3. Is your stock holding better, going sideways, or even going up while the index flushes?
4. The first bar should ideally:
   - Close near its high (close in top 25-30% of range)
   - Have decent volume (above average, or at least not terrible)
   - Show the stock is NOT following the index lower

**Intraday relative strength signals in first 5-15 minutes:**
- "Supply shoot" pattern in index = index opens, tries to go up, gets sold → weak
- "Rolling out of bed" = index makes lower move on 9:35 bar
- Your stock stays flat/up during this = **intraday RS**
- This RS in first 15 minutes is the "best crystal ball" for ORB success

### Entry

- **Entry:** Buy stop above the **first 5-minute candle's HIGH** (+1 cent)
- Entry placed as a buy stop limit order
- Can also enter on break to new high of day if that happens quickly (first 15 min)

### Stop Loss

- **Stop:** Below the **first 5-minute candle's LOW** (NOT the day's low — they may be different)
- The stop is the specific first-bar low
- "ORB stop is below the first 5-minute candle low. That's your risk. If it breaks that, the setup is invalid."

### Exit Rules for ORB

**Primary exit:** Back-to-back 5-minute closes below the 5-minute 6 EMA
**Secondary exit (ADR Fuel Tank):**
- Track move from day's low to current price
- When move ≥ 20-day ADR% → "fuel is used"
- "1.5x to 2x ADR from low = stock is likely done for the day, especially if rolling over"
- Tesla example: 20-day ADR = 4.1%, stock moved 4.45% → fuel exhausted → exit when closes below 5-min 6 EMA

**Why the 5-min 6 EMA:**
- Best ORBs don't close below the 5-min 6 EMA until the fuel is used
- Once fuel exhausted AND closes below EMA → that's your exit signal

---

## Setup 4: Shakeout Demand Tail (SDT)

### What is a Shakeout Demand Tail?

A bar where the stock **breaks below a recent low** (shakes out stops), then REVERSES and closes **above** the area it broke below. The "tail" is the long lower wick created.

### Exact Criteria

1. Stock in an uptrend (daily MAs in order, RS strong)
2. Bar opens **above** the 10 EMA or 21 EMA
3. Price dips **below** the 10 EMA or 21 EMA intraday (or below a key support level)
4. Price **recovers** and closes back ABOVE the EMA/support
5. Bar creates a **long lower tail/wick**
6. This shakeout clears out weak holders → demand is absorbing all the supply

**Ideal scenario:** SPY is weak/flushing on that same bar, but the stock recovers anyway → massive positive divergence signal

### Entry

- Buy stop above the **shakeout bar's HIGH** (+1 cent)
- Can be placed same day (if bar close looks right) or next morning

### Stop Loss

- Below the **shakeout bar's LOW** (below the tail)
- "If it breaks the tail low, the shakeout demand isn't real. Get out."

### Exit

- Same as trigger bar: sell 1/3 at 2× risk, trail 10 EMA / 21 EMA

---

## Setup 5: Gap Down Reversal Bar (GDRB)

### What is a Gap Down Reversal Bar?

A daily bar that:
- **Opens below** the prior day's LOW (gap down)
- Potentially dips even further intraday
- Then **recovers** and closes above a key MA (typically 21 EMA or 50 SMA)

This creates an "island of selling" that gets reversed by buying demand. Very powerful when the stock is a clear RS leader.

### Exact Criteria

1. Stock gaps down at open (opens below prior day's low)
2. May undercut recent swing lows (triggers stops)
3. Closes **above** 21 EMA or 50 SMA on daily
4. Ideally creates a "V-shape" intraday
5. Stock shows positive divergence vs market during the recovery

**Jack's example:** Tesla earnings gap-down — gapped down, undercut prior lows, then reversed and closed above 21 EMA. This is an INMERELO opportunity on the 5-minute chart.

### Entry

- If taking on same day: buy on reclaim of key MA (21 EMA or 50 SMA)
- Next day: buy stop above the gap down reversal bar's HIGH
- Can also trade the 5-minute INMERELO pattern during the intraday reversal

### Stop Loss

- Below the **reversal bar's LOW** (or below the undercut low if it went there)

---

## Setup 6: High Tight Flag

### What is a High Tight Flag?

A stock that:
1. Advances **100%+ in less than 8 weeks** (can be sparked by news/catalyst)
2. Pulls back from peak to trough **less than 25%** (showing tremendous strength)
3. Consolidates in a tight flag/base pattern with declining volume
4. Breaks out of the flag

### Exact Criteria

- Move from base to peak: **≥ 100% in ≤ 8 weeks**
- Maximum pullback from peak: **< 25%** (if 500% gain, apply common sense — 30% pullback may be fine)
- Volume should **dry up severely** in the flag
- Price should tighten in a tight Darvis Box or VCP within the flag
- Ideally setting up on 10 EMA or 21 EMA

> "Apply common sense: if the stock goes up 500% and pulls back 30%, that's still showing enormous strength."

### Entry / Stop / Exit

- Same as Trigger Bar: entry above flag high, stop below flag low (or trigger bar low within flag)
- These can be massive moves — ride with 10 EMA / 21 EMA

---

## Entry Rules

### Universal Entry Rules (All Setups)

1. **Only buy with the wind at your back** — index (QQQ or SPY) should not be in a confirmed downtrend
2. **ADR check before every entry:**
   - If stock has already moved ≥ its 20-day ADR% from day's low → skip (fuel used)
   - If gap at open already used 50%+ of ADR → log warning, be cautious
3. **Use buy stop limit orders** — never chase with market orders
4. **Limit distance:** 0.25%–1% above entry trigger level
5. **Risk check:** Initial risk % (entry minus stop) must be meaningful but not exceed 20-day ADR%
6. **Intraday RS check:** At time of entry, is the stock showing RS vs appropriate index?
7. **Candle quality at entry bar:**
   - Close should be in top 25-30% of the bar's range
   - Bar body should be > 50% of total range (bullish character)
8. **Group/sector confirmation:** Is the sector ETF showing strength? Even better: are multiple stocks in the group breaking out simultaneously?

### Entry Timing

- **Swing trades (Trigger Bar, SDT, GDRB):** Place buy stop premarket for next day breakout
- **ORB:** Enter during first 5 minutes (9:30–9:35 ET) — buy stop above first 5-min high
- **INMERELO:** Enter any time during day when reclaim candle forms after 2+ closes below 6 EMA
- **High Tight Flag:** Same as trigger bar — premarket buy stop

---

## Stop Loss Rules

### Stop Placement by Setup

| Setup | Stop Location | Rule |
|-------|--------------|------|
| **Trigger Bar** | 1 cent below trigger bar LOW | Not day low — specific trigger bar low |
| **ORB** | Below first 5-min candle LOW | Not day low — specific first bar low |
| **INMERELO** | Below reclaim bar LOW | Tight — if price returns there, setup dead |
| **SDT** | Below shakeout bar LOW | Below the tail |
| **GDRB** | Below reversal bar LOW | Below the intraday undercut low |
| **High Tight Flag** | Below flag LOW (trigger bar low inside flag) | Tight VCP low |

### Stop Management Rules

1. **Initial stop = most logical structural stop** (see table above). Not the day's low unless they're the same.
2. **Free roll rule:** When position moves +2× initial risk → sell 1/3 → remaining position is risk-free
   - Example: Stop was $3 below entry → sell 1/3 when up $6 → lock in $6 profit → 2/3 of position now "free"
3. **Move stop to breakeven** after free roll (the remaining 2/3 now has zero risk)
4. **Trail stop** on 10 EMA / 21 EMA daily — back-to-back closes below = exit signal
5. **Climactic extension rule:** If stock shoots up quickly, well above 10 EMA → trail using daily bar LOWS (lower of day → lower of day...) rather than waiting for EMA close below

### Risk Per Trade

- Risk per trade: **0.25% to 1% of total account equity** per trade
- Typical position size: **10% of account** in each position
- With 10% position and 5% stop → risk = 0.5% of account (within range)
- With 10% position and 3% stop → risk = 0.3% of account (very good)
- Never risk more than 1% of account on a single trade

---

## Exit / Profit Taking Rules

### Partial Profit / Free Roll Rules

Jack's free roll framework (works for all setups):

```
Entry = $100, Stop = $97 (3% = $3 risk), 3 shares purchased = $300 invested, $9 total risk

Free Roll Target = $106 (2× $3 = $6 gain)
→ Sell 1 share at $106 → Lock in +$6 profit
→ Remaining 2 shares: each has $3 risk ($97 stop) = $6 remaining risk
→ $6 locked profit - $6 remaining risk = $0 net risk → FREE ROLL!

Now ride remaining 2/3 with:
→ 1/3 exit at 10 EMA back-to-back close below (avg gain: 28.82% per 500-trade study)
→ 1/3 exit at 21 EMA back-to-back close below (avg gain: 42.37% per 500-trade study)
```

**Alternative free roll at lower percentage:**
If there's overhead supply in the base, you can sell 1/3 into that supply level (even if it's not 2× risk) and then move stop up to reduce risk to zero.

### Intraday Exit Rules (ORB / INMERELO)

1. **Back-to-back 5-minute closes below 5-minute 6 EMA** = primary exit signal
2. **ADR Fuel Tank exhausted** (move from day low ≥ ADR%) + rolling below 5-min EMA = exit
3. For mega-cap stocks at 1.5×-2× ADR from low: "The probability of a quick A-shape reversal increases" → start tightening
4. Can use 5-minute 21 EMA as trailing exit (slightly looser, keeps you in longer trends)

### Daily/Swing Exit Rules

1. **Back-to-back daily closes below 10 EMA** → exit 1/3 of remaining position
2. **Back-to-back daily closes below 21 EMA** → exit remaining position
3. **First close below 10 EMA on high volume** after climactic run → consider exiting full position
4. **"Lower the day" technique for climactic moves:** When stock is up big and extended, trail using daily bar lows (rather than EMAs) to lock in more profit

### The 500-Trade Study Results (Jack's Own Data)

| Exit Trigger | Average Gain |
|-------------|-------------|
| First close below 10 EMA | 28.82% |
| First close below 21 EMA | 42.37% |
| Reward:Risk at 10 EMA exit | 5.71× |
| Reward:Risk at 21 EMA exit | 7.82× |
| Initial stop (avg) | 4.95% |

**Key insight:** The average reward:risk is nearly 6× to 8×. This means even a 30% win rate is hugely profitable if you ride winners.

---

## Risk Management

### Portfolio-Level Rules

1. **Max positions:** 6–10 open positions at once
2. **Position size:** ~10% of account per position (can vary by conviction)
3. **Risk per trade:** 0.25%–1% of total account equity
4. **Typical stop size:** 2.5%–10% (most often 2.5%–5% for swing trades)
5. **Be concentrated in leading stocks at opportune times** — don't over-diversify
6. **Optimal compounding scenario:**
   - 4 winners at 20% each, 6 losers at 10% each (40% win rate) = 10.2% compounded return over 10 trades
   - 3 winners at 21% each, 7 losers at 7% each (30% win rate) = 6.59% compounded

### The Reward:Risk Framework

Jack's preferred reward:risk range: **1:3 to 1:5** (risk 1 to make 3-5)

The math:
| R:R Ratio | Break-even Win Rate |
|----------|---------------------|
| 1:1 | 50% |
| 1:2 | 33% |
| 1:3 | 25% |
| 1:4 | 20% |
| 1:5 | 17% |
| 1:10 | 9% |

*"Aim somewhere in the 1:3 to 1:4 range consistently. Outlier trades (1:10, 1:20) will come — don't chase them, let them develop."*

### Progressive Exposure (Position Sizing Over Time)

> "Peel it back during losing streaks. Push during winning streaks."

**When to increase size (be aggressive):**
- Last 5-10 trades show consistent profit
- Market is clearly in a bull phase (NASDAQ above monthly 10 EMA)
- Your setups are working (algos in sync with your strategy)
- You're "in tune" with the market

**When to reduce size (be defensive):**
- String of 3-5 consecutive losses
- Market breadth deteriorating (% above 20-day MA falling)
- Your setups are failing (algo environment has changed)
- You're not feeling emotionally well
- In a choppy, non-trending market

> "When the market is NOT rewarding your strategy, that's NOT the time to push it harder. Scale back, observe, stay patient."

### The 80/20 Rule Applied to Trading

- 80% of your profits come from 20% of your trades
- Those big winners tend to cluster in favorable market periods
- You CANNOT know which trades will be the big ones → stay in all winners and let them run
- The rest of your trades just need to be small losses or small gains

---

## Market Conditions

### The Most Important Macro Filter

**91% of all great breakouts occur when the NASDAQ Composite is above its monthly 10 EMA.**

Only 9% of breakouts happen when NASDAQ is below monthly 10 EMA. This is from Jack's study of 3,000 breakouts from 1986–2022.

> "Get the macro right first. 91% vs 9% — the math speaks for itself."

### Daily Market Breadth (% Above 20-Day MA)

Jack uses these breadth indicators daily:
- **NCTW** = % of NYSE stocks above their 20-day MA
- **NDTW** = % of NASDAQ stocks above their 20-day MA
- **S5TW** = % of S&P 500 stocks above their 20-day MA

**Interpretation:**
| Breadth Reading | Market Condition | Action |
|----------------|-----------------|--------|
| > 75% above 20-day MA | **Overbought** | Reduce size, be very selective, bad time to chase |
| 50–75% | Neutral to mildly bullish | Normal trading conditions |
| 25–50% | Neutral to cautious | Look for strongest setups only |
| < 25% above 20-day MA | **Oversold** | Best long opportunities developing, wait for reversal confirmation |
| < 25% → recovering | **Sweet spot** | Market transitioning from oversold → rally = best breakout environment |

> "When the tide is with you, most boats rise. Trade in the direction of the tide."

### The Price Cycle (Weinstein/O'Neil Phases)

All stocks, ETFs, and indexes go through:
1. **Phase 1: Accumulation** — base building, flat, below/at key MAs
2. **Phase 2: Uptrend** — above all MAs, higher highs/lows, where you want to be LONG
3. **Phase 3: Distribution/Top** — topping out, stocks may still have high earnings (!), distribution
4. **Phase 4: Downtrend** — below all key MAs, don't be long

**The Phase 3 paradox:** Stocks often have their HIGHEST earnings reports at their HIGHS. The market is a discounting mechanism — it sells the peak of earnings while they're still excellent. Watch for this.

### Environment Types

| Environment | Setup Type | Action |
|------------|-----------|--------|
| Strong bull (NASDAQ above monthly 10 EMA, breadth 50%+) | All setups | Full position sizing |
| Choppy/transitional | INMERELO, ORB (intraday) | Smaller size, intraday only |
| Recovering from selloff | Trigger Bar, ORB | Wait for breadth < 25% → recovery signal |
| Bear market (below monthly 10 EMA) | None/minimal | Cash, minimal sizing, very selective |

> "In choppy markets: I've been managing most positions from an intraday basis. Not swing trading — just nailing intraday moves and getting out. Change your approach to match the environment."

---

## RS Line Rules

### What is the RS Line?

The RS (Relative Strength) Line measures how the stock is performing vs a benchmark (SPY or QQQ) over time. Jack uses a custom TradingView indicator: search "Jack Corsellis RS Line" — it's free.

### The Blue Dot Signal

A **blue dot** appears on the RS line when the stock's RS makes a new **52-week HIGH** vs SPY.

- This is Jack's #1 filter
- A blue dot means the stock is outperforming the market at the best rate in the past year
- Institutions are clearly accumulating
- "Relative strength often shows up BEFORE absolute strength" — the stock may still be in a base while the RS is at a new high

### RS Rules

1. **Target stocks where RS is at (or near) new 52-week high when they break out from a base**
2. Compare to **SPY** for most stocks
3. Compare to **QQQ** for tech-heavy names
4. RS at 52-week high while stock is still in a base = "basketball under water" = highest-quality setup
5. **RS line turning down** = warning signal even if price is still OK
6. **52-week RS lows (red dots)** = avoid those stocks entirely
7. When comparing two stocks in same sector → buy the one with higher RS always

**From Enphase Energy vs First Solar example:**
- Enphase had blue dots before its 3,700% run
- First Solar had red dots → went up only 142% in same period
- "The market was telling you what the better solar stock is"

---

## Volume Rules

### Base Volume Pattern (Ideal)

In a proper base/consolidation:
- **On the rallies:** higher volume (institutions accumulating)
- **On the pullbacks:** lower volume (sellers drying up)
- **Final contraction / trigger bar:** LOWEST volume of entire base

Volume pattern from left to right in base = declining overall (supply drying up)

### Volume at Breakout

- **High relative volume (RVOL) at breakout = confirmation**
- RVOL > 1.5× 20-day average = solid
- RVOL > 2× = very strong confirmation
- RVOL > 3× = exceptional confirmation
- The breakout bar should show notably more volume than the trigger bar (which had very low volume)

### Volume Contraction Tiers

| Volume vs 20-day avg | Interpretation |
|---------------------|---------------|
| < 30% | Extreme dry-up — best trigger bars |
| 30-50% | Strong contraction — excellent |
| 50-70% | Mild contraction — acceptable |
| 70-100% | Normal — not a trigger bar indicator |
| > 100% | Above average — check if it's on a down bar (distribution) |

### Volume and Distribution Warning

- High volume + price DOWN in base = **distribution** = institutions SELLING = avoid
- High volume + wide range DOWN bars = supply coming into market = dangerous

---

## Intraday Relative Strength

### Jack's Most Emphasized Concept for 2025/2026

> "Intraday relative strength is probably one of the most important trading concepts for breakouts. Study this, study the stocks that go on the big moves intraday, and look at them relative to the indexes."

### How to Read Intraday RS

1. Have the stock chart AND the appropriate index (SPY or QQQ) open side-by-side in 5-minute timeframe
2. Watch both during key moments (first 5-15 minutes, market reversals)
3. Ask: "When the index is making a low of day or flushing, what is my stock doing?"
4. If stock is flat or going up while index is flushing → **STRONG INTRADAY RS**

**Signal categories:**
- **Index: supply shoot** (opens, tries to go up, gets sold) + **stock: holds flat** = bullish divergence
- **Index: rolling out of bed (9:35 lower bar)** + **stock: flat or up** = very bullish
- **Index: new low of day** + **stock: flat or making new high** = exceptional strength

### "RS Precedes Absolute Strength"

A stock showing intraday RS in the first 15 minutes does NOT need to be going anywhere — the relative behavior vs the index IS the signal. The actual big move often comes 15-30 minutes later.

**Jack's MADNA example:**
- First 15 min: MADNA flat, going nowhere
- But: every time SPY flushed to new low of day, MADNA barely moved
- After 15 min: MADNA broke out and went on big trend
- "The relative strength that then precedes the absolute strength"

### Group/Theme Confirmation

The best setups occur when multiple stocks from the same group are showing intraday RS simultaneously:
- "If you have 10 quantum stocks all ORB-ing together and showing intraday RS vs QQQ → that's group theme confirmation"
- Individual RS + Group RS = highest conviction setup

---

## ADR% Fuel Tank Concept

### What is ADR%?

ADR = Average Daily Range (percentage). Specifically: **20-day ADR% excluding gaps.**

In TradingView: search "ADR%" indicator. Available free.

> "Think of 20-day ADR% as the fuel tank. From the day's low to the day's high — when that fuel is used, the stock typically struggles to go much further."

### How to Use ADR% for Trade Management

1. At market open, note the stock's 20-day ADR%
2. Note the day's low (established in first few bars)
3. Track the move: `move % = (current price - day low) / day low × 100`
4. Compare to ADR%:

| Move vs ADR% | Status | Action |
|-------------|--------|--------|
| < 50% of ADR | Plenty of fuel | Let trade run |
| 50-85% of ADR | Moderate fuel used | Stay alert, watch for exhaustion |
| 85-100% of ADR | Approaching exhaustion | Tighten trailing stop |
| ≥ 100% of ADR | Fuel exhausted | Look for exit on next EMA close below |
| ≥ 150% of ADR | Climactic extension | Very high probability of reversal — exit aggressively |

**Jack's Tesla example:** ADR% = 4.1%, Tesla moved 4.45% from low = 108% of ADR = fuel exhausted → exits on close below 5-min 6 EMA

### ADR% and the "A-Shape"

When stocks hit 1.5×-2× their ADR%:
> "The probability of a quick TP10, like a letter A shape reversal increases. This is especially true with mega-cap stocks."

For smaller momentum stocks (higher ADR%), they may sustain moves of 1.5× or 2× ADR. Use judgment based on the specific stock's character.

---

## Sector & Group Strength

### Why Sector Matters

William O'Neil's research: **nearly 50% of a stock's move is dependent on its sector and group.**

Stan Weinstein: "Two equal bullish charts will perform far differently if one is from a bullish sector while the other is from a bearish group."

Jesse Livermore: "If you cannot make money out of the leading active issues, you are not going to make money out of the stock market as a whole."

### How to Identify Leading Sectors

1. Look at sector ETFs: XLK (tech), XLE (energy), XLF (financials), XLV (healthcare), XLI (industrials), etc.
2. Compare their charts side by side — which one has:
   - Higher highs, higher lows
   - Price above all key MAs
   - RS line trending up with blue dots
3. Check sector ETF vs S&P 500: is the sector ETF's RS line making new highs?
4. The sector with the most blue dots on RS line = leading sector

### Leading Groups within Leading Sectors

Within a leading sector, there are leading groups (sub-industries):
- Example: Tech sector → semiconductors leading vs. software
- Example: Healthcare → biotech leading vs. pharma

Focus effort on stocks from **leading groups within leading sectors**. Best of both worlds.

### When Sector Strength Changes

Sectors rotate. The leaders today may not be leaders in 2 years. This is why:
- Review sector/group analysis weekly
- Watch for **RS line deterioration** in previously leading groups → reduce exposure
- Watch for **new sectors developing RS highs** → potential rotation opportunity

---

## Fundamentals for Growth Stocks

### The Three Most Important Fundamentals

1. **EPS (Earnings Per Share)** — accelerating growth, year-over-year
2. **Sales/Revenue** — accelerating growth, year-over-year
3. **Estimates/Guidance** — future guidance should be UP (market prices the future)

### What to Look For

- Sequential EPS growth year-over-year (consistent "staircase up")
- EPS acceleration: not just growth but *accelerating* growth (e.g., 15%, 22%, 31%, 45%)
- Sales acceleration following EPS
- Guidance beats + raised guidance for next quarter/year
- Institutional ownership growing (proxy: RS line at 52-week high = institutions buying)

### The Discounting Mechanism Paradox

> "The market often tops at the PEAK of earnings. Earnings can be at 999% YoY growth and the stock is rolling over — because the market is discounting FUTURE earnings that will be slowing."

Lesson: Don't fight the technical picture just because fundamentals look great. If the RS line is turning down and price is below MAs → exit.

### Using Market Smith / Other Tools

Jack uses Market Smith (now Investor's Business Daily tools) for fundamental analysis.

---

## Key Mistakes to Avoid

### Jack's Personal Biggest Mistakes (From His Own Career)

1. **Not cutting losses** — Not following the stop loss rule. Letting a 5% loss become 20-30%.
2. **Believing in stories** — Falling in love with a stock narrative instead of following price/RS
3. **Listening to others instead of the market** — Confirmation bias: seeking out opinions that confirm your existing position
4. **Taking bad random trades** — Trading setups that don't meet all criteria, out of boredom or FOMO
5. **Selling winners too early** — "This is probably my biggest mistake over the years" — not riding the 10/21 EMA trailing stops
6. **Selling winners too late** — The opposite: holding through EMA break because of hope
7. **Terrible mindset / emotional trading** — Making decisions from fear, anxiety, or ego
8. **Paying the price of ignorance** — Not doing the work, not studying enough setups
9. **Not working on myself** — Not addressing the mental/psychological side
10. **Revenge trading** — After a loss, increasing size to "make it back" — usually makes it worse

### Common New Trader Mistakes

1. **Using wrong stop loss location** — Day's low instead of the specific trigger bar's low → worse R/R
2. **Not comparing stock to the correct index** — Tech stock vs SPY instead of QQQ (or vice versa)
3. **Trading in wrong market environment** — Buying breakouts when NASDAQ is below monthly 10 EMA
4. **Over-trading scan sessions** — Spending time watching every stock instead of focusing on A+ setups
5. **Holding too many positions** — Above 10 positions becomes very hard to manage; performance deteriorates
6. **Not free-rolling** — Not selling 1/3 to get to a risk-free position; riding winners with full initial risk
7. **Ignoring sector/group context** — Buying the weakest stock in a group instead of the RS leader
8. **Not studying deliberate practice charts** — Reading about setups is NOT the same as studying 10,000 examples
9. **FOMO-chasing** — Buying a stock that already ran well past its trigger bar / ORB range
10. **Underestimating the emotional difficulty** — Not preparing for the psychological toll of trading

### What Kills Accounts

> "The #1 account killer: large losses. Stop letting 5% losses become 30% losses. Losses work geometrically against you."

- Trader A: 50% win rate, +3/6/9/12/15% gains, -10/15/20/25/30% losses → **loses 48% of account in 10 trades**
- Trader B: 50% win rate, same R but tight stops (15/15/15/15/15% gains, 5/5/5/5/5% losses) → **highly profitable**

The difference is entirely in controlling downside.

---

## Daily Routine & Process

### Jack's Daily Process (from multiple videos)

**Night Before (Weekend scan on Sunday, daily scan each evening):**
1. Assess macro: Is NASDAQ above monthly 10 EMA?
2. Check market breadth (NCTW, NDTW, S5TW) — overbought / oversold?
3. Identify leading sectors (which sector ETFs show strength?)
4. Scan stocks: RS line at new 52-week highs, within 5% of pivot, volume drying up
5. Build watchlist of potential setups for next day
6. Note key levels: prior day's high, key MAs, potential entry prices, stop prices
7. Place conditional buy-stop orders for next day's trigger bar setups

**Pre-Market (60-90 min before open):**
1. Check pre-market action on watchlist stocks
2. Any news that could change the setup?
3. Adjust orders if needed (stock gaps up above intended entry → reassess)
4. Review all open positions: still above key MAs? Any premarket warning signs?

**Market Open (9:30-10:00 ET — most critical):**
1. Watch first 5-minute bar on all watchlist stocks
2. Compare each stock's first bar vs appropriate index (SPY or QQQ)
3. Identify intraday RS: "Which stocks are NOT following the index lower?"
4. ORB entries: above first 5-min high if showing RS
5. Note: which stocks are showing strength for potential INMERELO setups later

**During the Day:**
1. Monitor INMERELO opportunities: 2+ closes below 5-min 6 EMA → watch for reclaim
2. Manage open positions: track ADR% fuel usage, trail with 5-min 6 EMA
3. Avoid overtrading; focus on A+ setups only
4. Log all trades: entry, stop, reason, grade

**End of Day:**
1. Review all trades: what worked, what didn't?
2. Update model book / chart database with notable setups
3. Mark up any new potential trigger bar setups for next day

**Weekly:**
1. Full sector rotation review
2. Review RS leaderboard — any new blue dots?
3. Analyze own trading stats: win rate, R/R, % of plan followed
4. If losing streak: reduce size, do more bar-by-bar review, don't push

---

## What Ron's Bot Is Missing

*Cross-referenced with BOT_IMPROVEMENT_IDEAS.md — Jack's methodology vs current bot capabilities*

### Critical Missing Features (Jack Heavily Emphasizes These)

#### GAP 1: No Market Breadth Filter ❌ 🔥🔥🔥🔥🔥
**What Jack does:** Checks % of stocks above 20-day MA daily. Adjusts position size/selectivity.
**What bot does:** Enters signals with zero awareness of market-wide conditions
**Impact:** Bot could be trading at full size during overbought (>75%) conditions = worst odds
**Fix needed:** Fetch NCTW/NDTW/S5TW daily. Apply as market gate.

#### GAP 2: Wrong Stop Loss Location ❌ 🔥🔥🔥🔥🔥
**What Jack does:** Places stop 1 cent below the TRIGGER BAR's low
**What bot does:** Uses `day_low` as stop = often much lower = terrible R/R
**Impact:** Every trade has worse R/R than it should. Tighter stop = better R/R on every single trade.
**Fix needed:** Find lowest-volume bar in last 3 bars of base, use THAT bar's low as stop.

#### GAP 3: No True ORB Stop Logic ❌ 🔥🔥🔥🔥
**What Jack does:** ORB stop = below first 5-minute candle LOW specifically
**What bot does:** Uses day_low (might be same, might not be)
**Impact:** Incorrect stop placement for 5-min ORB setups
**Fix needed:** For tf="5 mins", stop = first_bar['low'] - 0.01 (specific first bar, not day low)

#### GAP 4: No INMERELO Logic ❌ 🔥🔥🔥
**What Jack does:** Runs INMERELO detection throughout the day (6 EMA reclaims)
**What bot does:** Only runs at market open (first bar). Misses all intraday setups.
**Impact:** Missing Jack's self-described "#1 favorite setup for 2026"
**Fix needed:** New `evaluate_inmerelo()` method with 5-min 6 EMA reclaim detection + MACD (6,20,9)

#### GAP 5: RS vs SPY not QQQ ❌ 🔥🔥🔥🔥
**What Jack does:** RS vs SPY for non-tech, vs QQQ for tech stocks
**What bot does:** Always uses QQQ → skews RS for energy, healthcare, materials stocks
**Impact:** Non-tech stocks look weaker than they are; some signals missed
**Fix needed:** Add SPY as second RS benchmark, use whichever is higher (or sector-appropriate)

#### GAP 6: No ADR% Fuel Tank Exit ❌ 🔥🔥🔥
**What Jack does:** Tracks intraday move vs 20-day ADR%; exits when fuel exhausted + EMA break
**What bot does:** No intraday monitoring after entry. Only premarket stop management.
**Impact:** Trades held too long on exhausted stocks; too short on stocks with fuel remaining
**Fix needed:** Post-entry intraday ADR% tracking + 5-min 6 EMA trailing exit

#### GAP 7: No 5-Minute 6 EMA Trailing Exit ❌ 🔥🔥🔥
**What Jack does:** "Back-to-back closes below 5-minute 6 EMA = exit" for all intraday setups
**What bot does:** No intraday monitoring after order fill
**Impact:** Intraday profits can evaporate (no exit logic during the day)
**Fix needed:** Intraday monitor loop: track bars, detect back-to-back closes below 5-min 6 EMA

#### GAP 8: No Free Roll / Breakeven Logic ❌ 🔥🔥🔥🔥
**What Jack does:** Sell 1/3 at 2× initial risk, move stop to breakeven for remainder
**What bot does:** Age-based rules (3-5 days) but no price-based free roll
**Impact:** Full initial risk held on all positions even after +2× move
**Fix needed:** Price-triggered free roll: if position up ≥ 1R, sell 1/3 + move stop to breakeven

#### GAP 9: No Sector/Group Filter ❌ 🔥🔥
**What Jack does:** Checks sector ETF RS before trading any stock in that sector
**What bot does:** No concept of sector membership or sector RS
**Impact:** Can enter stocks from weak/lagging sectors = lower win rate
**Fix needed:** Map stocks to sector ETFs (GICS sector), compare sector ETF RS vs SPY

#### GAP 10: No "Refuses to Break" Multi-Day Filter ❌ 🔥🔥
**What Jack does:** Checks if stock held flat/up on days when SPY was weak (multi-day lookback)
**What bot does:** Single-bar positive divergence check only
**Impact:** Missing a powerful filter for identifying true RS leaders
**Fix needed:** Compute "resilience score" across last N market down-days (QQQ < -0.5%)

### What the Bot Already Does Well ✅

1. **RS Line at 52-week high detection** — correctly identifies blue dot equivalent
2. **MA Clustering** (10/21/50 within 2%) — aligned with Jack's filter
3. **Volume analysis** — RVOL threshold, contraction in base
4. **ADR20 gate** — prevents buying stocks that already ran > ADR
5. **PDH gate** — break above prior day's high (breakout confirmation)
6. **Inside bar / special bar detection** — trigger bar approximation
7. **Base quality scoring** — dynamic window, higher lows, quantile-based
8. **Positive divergence bonus** — QQQ down while stock flat/up
9. **Interactive Brokers integration** — same broker Jack uses
10. **GTC stop orders** — correct order management approach

### Implementation Priority Order

1. 🥇 **Trigger Bar Stop Logic** — 1 hour, immediate R/R improvement on EVERY trade
2. 🥈 **RS vs SPY addition** — 2 hours, better RS signal for non-tech stocks
3. 🥉 **ORB-Specific Stop** — 2 hours, clean ORB risk management
4. 🏅 **ADR Gap Check at Open** — 30 min, easy win
5. 🏅 **Market Breadth Filter** — 4 hours, biggest strategic improvement
6. 🎖️ **Free Roll Logic** — 3 hours, better trade management
7. 🎖️ **Score Summary Report** — 1 hour, better visibility
8. 🎖️ **Trigger Bar Volume Score Boost** — 1-2 hours
9. ⭐ **INMERELO Framework** — 5-8 hours, adds entirely new trade type
10. ⭐ **Sector Strength** — complex, do last

---

## Ideas for Multi-Strategy Bot

Based on Jack's complete methodology, here's what a comprehensive multi-strategy bot would look like:

### Strategy Architecture

```
BreakoutBot (current)
├── Strategy A: Trigger Bar Swing Trade
│   ├── Detection: Daily chart trigger bar (low volume narrow bar)
│   ├── Entry: Buy stop above trigger bar high (premarket)
│   ├── Stop: 1 cent below trigger bar low
│   └── Exit: Free roll 1/3 + trail 10/21 EMA daily
│
├── Strategy B: Opening Range Breakout (ORB)
│   ├── Detection: 5-min first bar + intraday RS vs index
│   ├── Entry: Buy stop above first 5-min high (at open)
│   ├── Stop: Below first 5-min low
│   └── Exit: ADR fuel + back-to-back 5-min 6 EMA close below
│
├── Strategy C: INMERELO
│   ├── Detection: 2+ closes below 5-min 6 EMA + MACD(6,20,9) + reclaim candle
│   ├── Entry: Above reclaim bar high (any time during day)
│   ├── Stop: Below reclaim bar low (tight)
│   └── Exit: Back-to-back 5-min 6 EMA closes below + ADR fuel
│
└── Strategy D: Shakeout Demand Tail (SDT)
    ├── Detection: Daily bar that undercuts MA then recovers
    ├── Entry: Buy stop above SDT bar high
    ├── Stop: Below SDT bar low
    └── Exit: Free roll 1/3 + trail 10/21 EMA daily
```

### Common Filters (All Strategies)

```python
# PRE-TRADE GATES (must pass all):
gate_macro = nasdaq_above_monthly_10ema()          # 91% of breakouts
gate_breadth = market_breadth_pct() < 75           # Not overbought
gate_rs = rs_at_52w_high(vs="SPY")                 # Blue dot
gate_sector = sector_etf_rs_positive()             # Leading sector
gate_daily_trend = price_above_10_21_50_ma()       # Phase 2 uptrend
gate_adr = adr_remaining() > 0.3                   # 30%+ fuel remaining
gate_intraday_rs = stock_showing_rs_vs_index()     # Real-time divergence
```

### New Code Modules Needed

1. **`market_breadth.py`** — Fetch NCTW/NDTW/S5TW daily. Cache for session.
2. **`rs_calculator.py`** — RS vs both SPY and QQQ. Use sector-appropriate benchmark.
3. **`trigger_bar_finder.py`** — Find last 3 bars, identify lowest-volume bar, return its low.
4. **`inmerelo_detector.py`** — 5-min chart monitor: 6 EMA tracking, reclaim detection, MACD (6,20,9).
5. **`adr_tracker.py`** — Track intraday ADR% usage. Alert when approaching exhaustion.
6. **`ema_trail_exit.py`** — Monitor 5-min chart: detect back-to-back closes below 6 EMA or 21 EMA.
7. **`free_roll_manager.py`** — Price-triggered: if up ≥ 1R, sell 1/3, move stop to breakeven.
8. **`sector_mapper.py`** — Map symbol to sector ETF, compute sector RS vs SPY.
9. **`intraday_rs_monitor.py`** — Real-time: compare stock bar vs SPY/QQQ bar during formation.

### Expected Impact of Full Implementation

| Feature | Expected Win Rate Impact | R/R Impact |
|---------|------------------------|-----------|
| Trigger Bar Stop | +0 win rate | +0.3-0.5R per trade (tighter stop) |
| Market Breadth Filter | +15-25% win rate | Better trade selection |
| RS vs SPY | +5-10% signal quality | Better stock selection |
| ORB Stop Fix | +0 | +0.15-0.3R per trade |
| Free Roll Logic | +5% (removes risk-free exposure) | -20% drawdown |
| INMERELO Strategy | Adds 2-3 new trade types/week | New income stream |
| ADR Fuel Exit | +0 | Better intraday exits |
| 5-min EMA Exit | +0 | Better intraday exits |
| Sector Filter | +5-8% signal quality | Fewer bad trades |
| **Total Combined** | **+25-40% win rate** | **+0.5-1.0R average R/R** |

---

## Appendix: Key Numbers Reference

| Metric | Value | Source |
|--------|-------|--------|
| % of breakouts in NASDAQ bull market | 91% | Jack's 3,000-trade study |
| Market breadth overbought threshold | > 75% above 20-day MA | Jack's breadth analysis |
| Market breadth oversold threshold | < 25% above 20-day MA | Jack's breadth analysis |
| Trigger bar volume threshold | < 50% of 20-day avg | Multiple videos |
| INMERELO min closes below 6 EMA | 2 | INMERELO tutorial |
| INMERELO candle: open percentile | ≤ 40th | INMERELO tutorial |
| INMERELO candle: close percentile | ≥ 70th | INMERELO tutorial |
| MACD settings for INMERELO | (6, 20, 9) | Jack's custom settings |
| Free roll target | 2× initial risk distance | Risk management video |
| Avg gain at 10 EMA exit | 28.82% | Jack's 500-trade study |
| Avg gain at 21 EMA exit | 42.37% | Jack's 500-trade study |
| Avg R/R at 10 EMA exit | 5.71× | Jack's 500-trade study |
| Avg R/R at 21 EMA exit | 7.82× | Jack's 500-trade study |
| Typical initial stop | ~5% (2.5-10% range) | Jack's 500-trade study |
| Ideal positions in portfolio | 6-10 | Risk management video |
| Risk per trade (% of account) | 0.25%-1.0% | Risk management video |
| Position size (% of account) | ~10% per position | Risk management video |
| High Tight Flag: min move | 100%+ in ≤ 8 weeks | Setup video |
| High Tight Flag: max pullback | < 25% from peak | Setup video |
| ADR exhaustion threshold | ≥ 100% from day low | ORB/INMERELO videos |
| ADR concern threshold | ≥ 85% | ADR fuel tank concept |

---

*This knowledge base was compiled from 15+ Jack Corsellis YouTube video transcripts including:*
- *Trigger Bar Breakout Setup videos (46psYkcT98w, tUebGPDMzzs)*
- *INMERELO videos (F46tSqqys5A, g0Df6b9OOu0, qYTLQDiU2dk, JFifsUsGBlM)*
- *ORB videos (WmrCrQbIqHw, 7GcJR1RiwYA)*
- *Blueprint Course: Parts 1-4 (G-ZE0re4SOo, mg6HpTqY2Pk, Ru0uUObd66w, W8-ndgHe5II)*
- *Risk Management (N80ynz_ANOw)*
- *RS Line explanation (zuvamKsmaQw)*
- *Shakeout Demand Tail (blV3b2L7_jg)*
- *Exit rules (tbpJtuTfiKQ)*
- *Market breadth (SXl92I6tzds)*
- *Intraday RS importance (ng1EX0ESbOU)*
- *Algos and modern market structure (JFifsUsGBlM)*
- *9 Areas to Master Breakouts (wGQSfWKPVxg)*
