# Jack Corsellis — Stock Selection, Scanning & Risk Management

> Synthesized from 15 YouTube videos. Sources marked [V1]–[V15] throughout.
> Videos: Risk Management [V1], Trading Station Setup [V2], Screen for Best US Stocks [V3],
> Pro Traders Focus on Best Stocks [V4], Buy Pullbacks in Leading Stocks [V5],
> Enter Trades on Pullbacks in Hottest Momentum Stocks [V6], Improve Stock Selection & Entries [V7],
> Elite vs Retail Traders [V8], Enter Like Day Trader Hold Like Swing Trader [V9],
> 3 Trading Strategies [V10], Trigger Bar Setup [V11], Shakeout Demand Tail [V12],
> Deliberate Practice (Live Coaching) [V13], 3 Things to Improve Win Rate [V14],
> Algos Have CHANGED The Market [V15]

---

## How to Build a Watchlist (Step by Step)

### Step 1 — Start with the Market Environment
- First, determine if the market is in a confirmed uptrend, correction, or bear phase
- Only focus on the long side during confirmed uptrends
- Look at QQQ (NASDAQ 100) and SPY (S&P 500) as the primary barometers
- In choppy or bear markets, reduce position size drastically or go to cash [V1]

### Step 2 — Identify the Leading Groups/Themes
- Before picking individual stocks, identify which **sectors/themes** are leading
- Use sector ETFs as your barometer: XLK (tech), XLE (energy), XLF (financials), XLV (healthcare), GDX (gold miners), SIL (silver miners)
- The strongest stocks come from the strongest groups — don't fight this
- Group theme confirmation is one of the most important filters [V14]
- Example: If GDX is showing a bullish 5-minute ORB candle, THEN look at individual gold miners like KGC, GOLD, AGI [V14]

### Step 3 — Screen for Leading Stocks in Leading Groups
- Within leading groups, look for stocks displaying the most **relative strength** vs the index
- RS criteria:
  - Stock must be outperforming the QQQ or SPY on a daily basis
  - Stock making 52-week highs while the index is pulling back = very bullish signal
  - Stock holding key moving averages while others break down [V4]
- Use Market Surge / stock screeners with RS Line filters [V2, V3]

### Step 4 — Analyze the Daily Chart
- Look for stocks that are:
  1. **Above ALL key daily moving averages**: 10 EMA, 21 EMA, 50 SMA, 65 EMA
  2. **Building a constructive base** (flag, wedge, Darvis box, VCP, cup-and-handle)
  3. **Volume drying up** during the base — this is critical (supply is drying up)
  4. **Not extended** from the 10-day EMA (no chasing)
- Add only these stocks to a focused watchlist of ~20–30 names [V2, V3, V4]

### Step 5 — Group by Theme on Your Screen
- Use multiple monitors (Jack uses 43" 4K TVs — cheap and larger than monitors)
- Group ~100 live charts by sector/theme:
  - Precious metal miners (GLD, SLV, GDX, SIL + ~15 individual miners)
  - Semiconductors (SOX ETF + leading semis)
  - Quantum computing stocks
  - Clean energy/alternative energy
  - Crypto-related
  - Mega caps (NVDA, TSLA, MSFT, etc.)
  - Biotech/healthcare
- This lets you see instantly WHERE the algos are going [V14]

### Step 6 — Maintain a Focused Watchlist
- 20–50 names maximum — focus on quality, not quantity
- Update it daily/weekly — remove underperformers, add new leaders
- The best watchlists have A+ setups with: right daily chart context + right sector + tight setup
- Prioritize stocks that have shown the ability to build bases AND trend along the 10-day EMA [V14]

---

## Screening Criteria (Exact Filters)

### Core Daily Chart Filters
| Filter | Criteria |
|--------|----------|
| Price | Above $10 (or appropriate for your capital) |
| Average Daily Volume | $25M+ average dollar volume (50-day avg) |
| Relative Strength | Among top performers in its sector vs SPY/QQQ |
| Position vs MAs | Above 10 EMA, 21 EMA, 50 SMA, 65 EMA |
| Base Type | Flag, wedge, Darvis box, VCP, cup-and-handle |
| Volume in Base | Declining/drying up (supply drying out) |
| EPS/Sales | Strong fundamentals — look for big estimate revisions (Market Surge) |
| 52-Week | Ideally at or near 52-week highs |

### The 20-Day ADR% — The Most Important Risk Metric
- **20-day ADR% = Average Daily Range % (excluding gaps) over last 20 days**
- This tells you how "quick" or volatile the stock is relative to its own history
- The QQQ and SPY average around 1% ADR over a year — most leading stocks are much higher
- Use this metric to gauge:
  - If initial stop risk is reasonable (target: stop = ¼ to ½ of 20-day ADR%)
  - If the stock has used up its "fuel tank" for the day (when price has moved = its full ADR%)
  - If reward potential is favorable vs risk [V10, V14, V15]

### Examples of ADR% Usage
- Stock ADR = 4%, initial stop = 1% → that's ¼ of ADR → GOOD, proceed [V14]
- Stock ADR = 4%, initial stop = 3% → that's ¾ of ADR → too wide, skip or size down [V14]
- Stock ADR = 13%, stop at 8.5% → nearly full ADR → DON'T take that trade [V10]
- Stock has moved 4.5% intraday with ADR = 4.1% → fuel tank used up → EXIT [V15]

### Intraday Screening Criteria (For OBs and IMLs)
Look for these on the 5-minute chart in the first 30 minutes:

**For Opening Range Breakouts (ORBs):**
1. **Strong bullish 5-minute opening candle** — opens near low, closes near high of bar
2. **Group theme confirmation** — other stocks in the same sector doing the same
3. **Intraday relative strength** vs SPY or QQQ (compare the bar side-by-side)
4. **Daily chart context** — stock near key MAs, not extended
5. **Relative volume** — doesn't need to be huge; 1–2x average is fine; focus on price action [V14]

**For IMLs (Intraday Mean Reversion Longs):**
1. Stock **flushes down** toward a key daily MA (10 EMA, 21 EMA, 50 SMA, 200 SMA)
2. **V-shape or U-shape** reversal forming intraday
3. **5-minute candle reclaims the 5-min 60 EMA** (orange line) — bullish bar
4. **MACD turns positive** (custom settings: 6-2-9 — faster than default)
5. **Intraday relative strength** at and post entry vs QQQ/SPY
6. Stop = below low of the 5-min 60 EMA reclaim candle [V10, V15, V13]

---

## Pullback Setups (Criteria, Entry, Stop, Exit)

### The 3 Core Setup Types

#### 1. Trigger Bar (Buy Stop Limit Order)
**What it is:** Low-volume inside day (or near-inside day) around a key daily MA — signals price contraction before expansion. Derived from Toby Crebel's work on price contraction/expansion cycles. [V11]

**Context required:**
- Stock in strong uptrend, above all key daily MAs
- Ideally after a significant earnings or news catalyst
- Volume drying up in the base (lowest vol bar often precedes breakout)
- Can be a flag, wedge, Darvis box, VCP

**Where to look:** Around 10 EMA, 21 EMA, or 50 SMA (in that order of priority for momentum stocks)

**Entry method — Buy Stop Limit Order:**
- Buy Stop price = high of the trigger bar
- Limit = 0.25%–1.0% above the buy stop (defines max fill price)
- This prevents getting filled on a gap-up at a terrible price
- Stop loss = 1 cent below the low of the trigger bar (or below the 21 EMA / base lows)
- Best for: people who can't watch the market live [V10, V11]

**Initial risk target:** ¼ to ½ of the 20-day ADR%

**Exit:**
- Initial: tight stop below low of trigger bar or key MA
- Trail: daily lows, then 10 EMA, then 21 EMA if trend extends
- Take partial profits if extended from 10 EMA (5-10% depending on stock's character)

#### 2. Shakeout Demand Tail (IML or Buy Stop)
**What it is:** Hammer-type candle (hammer, doji dragonfly, torii line) that forms around a key daily MA. Aka a "spring" in Wyckoff methodology, "shakeout +3" in Livermore methodology. [V12]

**What you're seeing:** Weak hands stopped out below a key level, then strong demand absorbs it and price reverses sharply. Volume may be high (selling pressure exhausted) or declining.

**Where to look:** 10 EMA, 21 EMA, 50 SMA — in order of strength for the stock:
- Strongest stocks: shakeout demand around **10 EMA**
- Momentum leaders: **21 EMA** is the "sweet spot"
- Large/mega caps: **50 SMA** also common

**Context required:**
- Stock undercuts recent lows or key MA (the "shakeout" part)
- Recovers strongly by close (demand absorbs the supply)
- NOT when stock is already extended above MAs

**Entry methods:**
1. **IML (intraday):** Buy through high of the 5-min 60 EMA reclaim candle, MACD turned with custom 6-2-9 settings. Stop = below low of that candle. Tightest stop possible.
2. **Buy Stop Limit:** Buy through high of the daily shakeout candle. Stop = 1 cent below the candle's low. [V12]

**The IML Advantage:** Allows you to enter WITHIN the formation of the shakeout demand tail at a tighter stop than waiting for the daily close. Example: Stock with 7% ADR — buy stop entry has ~8.5% stop, but IML entry = 1.5% stop. [V10]

#### 3. Gap Down Reversal Bar
**What it is:** Stock gaps down on open, shakes out under a key level or prior lows, then reverses hard. This is essentially a special case of the shakeout demand tail.

**Entry:** IML setup — watch for V-shape reversal, 5-min 60 EMA reclaim, MACD turn. [V10, V15]

### Pullback vs Breakout: When to Prefer Each

| Situation | Prefer Pullback (IML/Shakeout) | Prefer Breakout (ORB/Buy Stop) |
|-----------|-------------------------------|-------------------------------|
| Market environment | Choppy/volatile | Trending, confirmed uptrend |
| Stock position | At key daily MA (10/21/50) | Breaking out of base/flag to new highs |
| Risk/reward | Want tighter stop, better R:R | Trend-following momentum |
| Your activity level | Must be watching live (IML is active) | Can set and forget (buy stop limit) |
| Time of day | First 2 hours or final hour | Opening range (9:30–9:35 candle) |
| ADR context | Stock ADR wide — want tighter entry | ADR manageable at ¼–½ of range |
| Algo context | After V-shape reversal/flush | After price contraction, ready to expand |

**Key rule:** In choppy markets, pullbacks/IMLs are preferred because stops are tighter and the big breakouts often fail. In trending markets, both work but breakouts have more follow-through. [V9, V15]

### The 3-Question IML Framework [V13]
Before entering and holding an IML, ask:
1. **Is there intraday relative strength PRE-entry (first 15 min)?** → Yes/No
2. **Is there intraday relative strength AT entry (that specific 5-min candle)?** → Yes/No
3. **Is there intraday relative strength POST-entry (first 5–10 min after)?** → Yes/No

**If all three = YES:** This is potentially a 20% trade that makes up 80% of profits. Hold it. Don't sell prematurely.
**If any = NO:** Exit quickly or don't take the trade. The best ones never put you under pressure — they just go immediately.

---

## Risk Management Rules (Exact Numbers)

### Position Sizing
- **Never risk more than X% of account per trade** (Jack doesn't give exact % publicly, but implies 1–2% max risk per trade)
- Size position so that if stop is hit, total loss = planned risk amount
- Formula: Position size = Risk amount ÷ Stop distance in $

### Stop Loss Rules
- **Initial stop:** Place 1 cent below the low of the trigger bar / shakeout demand / IML reclaim candle
- **IML stops:** Often sub-1% of the stock's price (targeting < ¼ of the 20-day ADR%)
- **Buy stop limit stop:** Ideally ¼ to ½ of 20-day ADR%, never more than ½ unless exceptional A+ setup
- **Never average down into a losing position** — if stop is hit, exit [V1]

### The Buy Stop Limit — Defining Risk Ahead of Time [V10]
- Buy Stop trigger = high of trigger bar
- Limit = 0.25%–1.0% above trigger (defines max fill price)
- Stop loss = 1 cent below the low of the trigger/shakeout bar
- This prevents "gap fill" disasters where you get filled 10% above where you intended

### Daily Loss Limit [V1]
- If you hit your **maximum daily loss limit** — STOP trading for the day
- Jack implies a hard circuit breaker: when you're bleeding, stop the session
- Don't "revenge trade" after losses — this is where retail traders destroy accounts

### Free Rolling (Active Risk Mitigation) [V13]
- When a trade moves in your favor, "free roll" = move stop to break even or better
- **Quarter at 3R:** Sell ¼ of position when up 3× initial risk → remaining ¾ is "free rolled"
- **Back-stop method (Thomas's method):** Place limit sell for ¼ of position at 3R level. If it hits, you've locked in 3R on that part. If it doesn't, you stay in fully.
- This helps psychologically — you've de-risked the trade without exiting prematurely

### The 20-Day ADR% as Fuel Tank [V15]
- From low of day to high of day, if stock has moved ≥ its 20-day ADR%, **the fuel tank is empty**
- When fuel is used AND stock starts closing below 5-min 60 EMA → EXIT
- Don't hold hoping for more when the stock has already done its typical daily range
- Example: Tesla ADR = 4.1%, rallied 4.45% — fuel used → sold when it closed below 5-min 60 EMA

### Exit Rules (Intraday — IML/ORB) [V10, V13, V15]
1. **Back-to-back closes below the 5-minute 60 EMA (orange line)** → Exit immediately
2. **MACD turns negative** on 5-min chart (custom 6-2-9 settings) → Warning sign
3. **Stock starts lagging vs index** (index goes up, stock doesn't follow) → Exit proactively, don't wait for stop
4. **Stock has used its ADR% fuel** → Exit
5. **Approaching known overhead resistance** (50-day SMA, prior highs, gap) → Consider partial exit

### Exit Rules (Swing/Position Trades) [V10, V11]
1. **Trail stop along daily lows** for short-term holds
2. **Trail 10-day EMA** for medium-term trends
3. **Trail 21-day EMA** for longer trends (Livermore's "line of least resistance")
4. **Two closes below 10-day EMA** with volume → Reduce or exit
5. **As Darvas said:** "There's no reason to sell a rising stock" — let the stop do the work

### The "Get Out of What's Weak" Rule [V13]
- When holding multiple trades, actively identify the laggard
- If one stock is NOT following the index up while your other positions are, exit the laggard
- "Get out of what's weak, stay in what's strong"
- You lose ~0.4R proactively vs full 1R if you wait for the stop → much better outcome

---

## How the Algo Market Changes Things

### The New Reality [V15]
- **70–80% of daily trading volume on US stocks is algorithmic**
- This fundamentally changes intraday price movement patterns
- Stocks are highly correlated to indexes — they move together when algos are running
- BUT: positive divergences (intraday relative strength) often PRECEDE big moves

### Classic Algo Games [V13, V15]
**The Algo Trap Pattern:**
1. Algos take out the previous session's HIGH → longs get faked in
2. Immediately reverse and take out the LOW → longs stopped out, shorts enter
3. Then immediately reverse UP → shorts squeezed, trapped
4. Stock powers to new high of day

**What this means for your trading:**
- A stock making a new high of day in the first 5 minutes but then reversing IS NOT necessarily bearish — it could be the algo trap before the real move
- The KEY tell: does the stock form a V-shape and show intraday relative strength vs the index afterward?
- The algos also love to **fill gaps** — when there's a gap above, assume they'll fill it

### V-Shapes and U-Shapes Are The New Normal [V15]
- Forget waiting for perfect textbook daily chart patterns to fully mature before every entry
- The market now moves in V's and U's — flush hard, reverse hard
- Algorithms dominate the flush-and-reverse pattern
- IMLs are specifically designed to capture these V-shape reversals

### Intraday Relative Strength — The Most Important Signal [V15]
- "Relative strength precedes absolute strength"
- If a stock is going UP while the index is going DOWN → HIGH probability big move coming
- If a stock is going DOWN while the index is going UP → avoid it, it will get crushed when index turns down
- Look at the 5-minute candle side-by-side with QQQ or SPY — the difference should be obvious immediately

### Adapting Strategy to Market Environment [V9, V15]
- **Trending market:** Use buy stop limit orders, ORBs, swing trades along 10/21 EMA
- **Choppy market:** Use IMLs (tighter stops, better R:R), day-trade the intraday moves, don't hold overnight as much
- **Bear market / correction:** Drastically reduce size, go to cash, wait for the next confirmed uptrend
- Don't be rigidly one style — adapt. "There are times to be a position trader, swing trader, day trader. Be all of them and deploy the right tool." [V15]

### The Gap Fill Algo Pattern [V13]
- Algos love to fill gaps — when there's an obvious gap in the chart above/below price, high probability it gets filled
- Use this for targets: if there's a gap 2% above current price and that's within the 20-day ADR%, high probability it gets hit
- Similarly, gaps below current price may get visited during pullbacks

---

## Deliberate Practice Method

### The Framework [V13, V12]
Jack references deliberate practice (from the work on expertise):
- **Deliberate practice ≠ just doing more trades**
- It's focused, structured study with immediate feedback on specific skills

### How to Study Charts [V12]
1. **Pull up 50 charts of the biggest-moving stocks of the past year**
2. Set a basic liquidity filter: 50-day average dollar volume > $25M
3. Study their chart patterns looking specifically for the setups you want to trade:
   - Where did the shakeout demand tails form?
   - Around which moving average?
   - What did the volume look like before the big move?
4. Go back 50, 60, 70, even 100 years — the patterns are timeless

### Intraday Study Method (IML/ORB Practice) [V13]
Jack's live coaching sessions reveal his teaching method:
1. **Pause the chart before the trade signal** — ask "what's stronger, what's weaker?"
2. **Rank stocks 1-2-3 by strength** (don't just look at one chart)
3. **Compare the opening 5-min candle** across all stocks in the same sector
4. **Ask the 3-question framework:**
   - Is there intraday RS pre-entry?
   - Is there intraday RS at entry?
   - Is there intraday RS post-entry?
5. **Play forward bar by bar** and make real-time decisions

### Building Mental Representations [V10]
- When a stock is on its lows forming a shakeout demand tail, it looks TERRIBLE — it looks like a big ugly red bar
- You must be able to **visualize what the stock could look like by the close** if it reverses
- That terrible bar on the low BECOMES the shakeout demand tail by EOD if it rallies
- Study 100s of examples until you can see the potential before it happens

### Pattern Recognition Practice [V11]
From Toby Crebel's principle:
- "From periods of price contraction come price expansion"
- "From periods of price expansion come price contraction"
- Practice by marking these on old charts — identify the tightest bars, lowest volume areas
- Soon you'll see trigger bars, Darvis boxes, VCPs, flags as just different expressions of the same principle

### The 20%/80% Analysis [V13]
- Regularly analyze your trades: which 20% made 80% of the profits?
- What did those trades have in common?
  - All three intraday RS questions = YES
  - Stock was above all key daily MAs
  - Group/theme was confirming
  - Stop was ¼ to ½ of ADR%
- What did the losing 80% have in common?
  - Chased extended stocks
  - Ignored intraday weakness
  - Held through violation of 5-min 60 EMA

---

## Elite Trader Habits

### 1. They Use Multiple Tools (Swiss Army Knife Approach) [V10]
- Elite traders don't just have ONE setup — they have a full **trading toolbox**
- Tools: Buy Stop Limit Orders + IMLs + ORBs + shakeout demands + trigger bars
- They deploy the RIGHT tool for the current situation
- "Don't be the trader with just a hammer — everything looks like a nail"

### 2. They Think in Context, Not Vacuum [V13]
- Elite traders NEVER look at a stock in isolation
- They simultaneously assess:
  - The major indexes (QQQ, SPY)
  - The sector ETF (GDX, XLK, etc.)
  - 2–3 other stocks in the same group
  - The 20-day ADR% of the stock
  - Overhead resistance levels
  - The algo context (gap fills, stop hunt levels)
- When Francisco analyzed a Hood trade correctly: "Now you're doing what elite traders do — thinking through context and interrelatedness"

### 3. They Are "Ruthless" About Laggards [V13]
- Elite traders proactively exit weak positions WITHOUT waiting for the full stop
- If a stock isn't doing what it should be doing → exit immediately
- "Get out of what's weak, try and stay in what's strong"
- They'd rather lose 0.4R proactively than 1R passively

### 4. They Assign Probabilities [V13]
- Elite traders don't think in binary (up/down) — they assign probabilities
- "70% chance QQQ fills the gap and rolls over, 30% chance it breaks new highs"
- Then position sizing and exit strategies are built around those probability weights
- This stops emotional decision-making

### 5. They Focus on A+ Setups Only [V14]
- 4 confirmation filters:
  1. Daily chart context (stock near key MAs, not extended)
  2. Bullish opening 5-min candle (opens near low, closes near high)
  3. Group/theme confirmation (whole sector moving)
  4. Intraday relative strength vs major index
- If all 4 check out → it's an A+ setup → size up appropriately
- If 2–3 check out → maybe take a smaller position
- Elite traders skip B and C setups ruthlessly

### 6. They Let Winners Run [V10, V13]
- As Darvas said: "There's no reason to sell a rising stock"
- Trail stops rather than taking profits prematurely
- Use the 5-min 60 EMA as the guardrail — as long as it holds, stay in
- "The best trades just go immediately and don't put you under pressure" (Livermore echoed by Jack)
- Free roll into strength (move stop to break-even or better at 2–3R)

### 7. They Manage Multiple Positions Actively [V13]
- Monitor all open positions simultaneously vs the index
- Constantly rank: "Which is my strongest position? Which is weakest?"
- Allocate attention (and potentially add) to the strongest
- Exit the weakest proactively

### 8. They Study Incessantly [V12, V13]
- Go back and study leaders from every decade (50–100 years back)
- Pull up 50 charts of best-moving stocks every weekend
- Watch for the same patterns repeating across different eras
- "These patterns are timeless — Livermore knew them 100 years ago"

---

## What Retail Traders Get Wrong

### 1. Only Know How to Buy Breakouts [V15]
- If you only know how to buy breakouts, you miss the most asymmetric opportunities
- The biggest R:R often comes from buying the flush/reversal (IML), NOT chasing the breakout
- "If you can't trade IMLs, if you can't trade the flush, you're missing SO many of the best opportunities"
- Example: Tesla's earnings gap-down reverse bar was a massive IML opportunity — invisible to breakout-only traders

### 2. Buy Extended Stocks [V12, V14]
- Retail traders chase stocks that are already extended 10–15% above the 10-day EMA
- This puts them in the worst possible risk/reward position
- Jack: "I don't want to be targeting a shakeout demand tail when the stock is short-term extended"
- Context, context, context — the setup must occur when NOT extended

### 3. Look at Stocks in Isolation [V13]
- Retail traders look ONLY at the stock they want to buy
- They ignore: What is the index doing? What is the sector ETF doing? What are peer stocks doing?
- This leads to buying stocks in weak markets, sectors, and setups

### 4. Ignore Intraday Relative Strength [V15]
- "Intraday relative strength is — bar risk management — the most important concept for trading in algo-dominated markets"
- Most retail traders don't know what intraday relative strength is, let alone track it
- They buy the stock because the setup "looks good" — not because it's actually strong vs the index

### 5. Don't Understand the 20-Day ADR% [V15]
- They ride a stock that has already used up its full daily range
- Then wonder why it reversed when "the setup was so good"
- The fuel tank is empty — the stock physically can't go much higher that day

### 6. Use Stops That Are Too Wide [V10]
- Wide stops = small position sizes = underwhelming P&L even when right
- IML approach: sub-1% stop on a stock with 7% ADR = extraordinary asymmetry
- Buy-stop limit approach with 8.5% stop on same stock = poor risk/reward, skip it
- Find tighter entries (IML instead of buy stop) to get tighter stops

### 7. Don't Have a Trading Toolbox [V10]
- Retail traders learn ONE method and apply it to every situation
- Different market environments, stocks, and setups demand different tools
- They miss great IML opportunities because they "only trade breakouts"
- They hold through bad positions because they "don't day trade"

### 8. Don't Free Roll [V13]
- Retail traders either: (a) exit too early taking tiny profits, or (b) hold through full drawdowns
- Elite traders free roll — move the stop to break-even once at 2–3R, then let it ride
- This removes fear of loss and allows holding big winners

### 9. Mental Notes Instead of Rules [V13]
- Retail traders say "I'll remember to watch intraday RS" but don't build it into a systematic checklist
- Elite traders have explicit rules: 3-question IML framework, ADR% fuel tank, group confirmation, etc.
- "If you even have to think about the intraday RS for more than a split second — the answer is no"

### 10. Trade Against the Algo Pattern [V13, V15]
- Retail traders get faked into the algo trap (buy the new high, get stopped on the reversal)
- They don't recognize the classic sequence: take out the high → take out the low → reverse up
- "Start picking up on their little tricks, their telltale signs of what they are trying to do"

---

## Bot Scanning Improvements

Based on all 15 videos, here are the specific criteria that should be added to any automated scanner:

### Tier 1 — Daily Chart Pre-Market Scan
```
REQUIRED (eliminate anything missing these):
- Price > $10
- 50-day Average Dollar Volume > $25M
- Price > 10-day EMA
- Price > 21-day EMA
- Price > 50-day SMA
- Price > 65-day EMA (above ALL key MAs)
- 20-day ADR% (calculate: average of daily high-low / close, excluding gaps, x100)
- Base building: price in last 5–15 days within X% of the pivot area (not extended)
- Volume declining in base (today's volume < 20-day avg volume)

SCORING (rank higher if):
- Near 52-week high
- Stock making new highs while SPY/QQQ pulling back (RS divergence)
- Inside day or near-inside day (today's range < prior day's range)
- Lowest-volume bar in the recent base
- Group/sector ETF also above all MAs and near highs
- Recent earnings beat / revenue acceleration
```

### Tier 2 — Intraday Real-Time Scan (First 5 Minutes)
```
For ORB signals:
- 5-minute candle opens near low AND closes near high (bullish engulfing body)
- Price > yesterday's close (gap up or flat open)
- Stock above all key daily MAs (from pre-market scan)
- Relative volume (5-min RV) > 1.0x vs prior 20 sessions at same time
- Stock price change > SPY price change (intraday RS filter)
- Sector ETF peer stocks: ≥ 60% of peer group showing bullish 5-min candles

For IML signals:
- Stock has flushed down to 10 EMA, 21 EMA, 50 SMA, or 65 EMA (within 0.5%)
- Stock price currently below the prior session's close (showing weakness = flush)
- 5-min candle pattern: large lower wick relative to body (hammer forming)
- MACD (6-2-9) crossing from negative to positive on 5-min chart
- Price reclaims 5-min 60-period EMA with a bullish candle
- Stock's move UP in last 5-min bar > QQQ's move in same bar (RS filter)
```

### Tier 3 — Watchlist Filtering (Daily, Before Open)
```
UNIVERSE: All US-listed stocks with 50-day avg dollar volume > $25M

STEP 1 — Eliminate:
- Below any key daily MA (10, 21, 50, 65)
- Extended > 10% above 10-day EMA (depends on ADR%)
- ADR% < 2% (too slow for the strategies)
- No recent significant price trend (RS rank < top 30% vs SPY)

STEP 2 — Prioritize by:
1. Sector strength (sector ETF performance rank in last 5–20 days)
2. RS Line at new high
3. Volume dried up (recent volume < 50-day avg volume)
4. Setup type: inside day / trigger bar / shakeout demand at key MA
5. 20-day ADR% in useful range (3%–15%) — confirms stock is "quick enough"
6. Earnings catalyst in last 30 days (stocks trending after earnings can continue)

STEP 3 — Calculate for each watchlist stock:
- 20-day ADR% (primary risk metric)
- % distance from 10 EMA, 21 EMA, 50 SMA
- % distance from recent base pivot
- Sector rank (vs sector ETF YTD/30-day)
- Output: sorted watchlist with all these columns
```

### Sector ETF Monitoring (Must Have Live)
The bot should track these sector ETFs as real-time barometers:
- **GDX** — Gold miners barometer
- **SIL** — Silver miners barometer
- **XLK** — Technology
- **XLF** — Financials (Goldman, JPM, etc.)
- **XLE** — Energy
- **XLV** — Healthcare
- **QQQ / QQQM** — NASDAQ 100 (primary index)
- **SPY** — S&P 500 (primary index for comparison)
- **IBD 50 / IBD RS Leaders** — if available via API

### Key Calculated Fields to Add to Scanner Output
| Field | Formula | Why It Matters |
|-------|---------|---------------|
| 20-day ADR% | avg(high-low over 20 days, excl gaps) / close × 100 | Primary risk metric for stop sizing |
| % from 10 EMA | (price - 10EMA) / 10EMA × 100 | Extension check — don't buy >7–10% extended |
| % from 21 EMA | (price - 21EMA) / 21EMA × 100 | Pullback depth check |
| % from 50 SMA | (price - 50SMA) / 50SMA × 100 | Deeper pullback check |
| RS vs QQQ (5-day) | (stock 5-day return) - (QQQ 5-day return) | Relative strength score |
| RS vs SPY (5-day) | (stock 5-day return) - (SPY 5-day return) | For non-tech stocks |
| Volume Ratio (today) | today's volume / 20-day avg volume | Drying up = setup forming |
| Daily RS rank | % rank vs all stocks in universe | Universe-wide strength rank |
| Stop to ADR ratio | potential stop / 20-day ADR% | Must be ¼ to ½ for good setup |

### Intraday RS Score (Real-Time)
```
For each stock vs QQQ in the current 5-min bar:
- Stock % move in 5-min bar vs QQQ % move in same 5-min bar
- If stock +0.5% when QQQ -0.2% = strong RS signal
- Formula: RS_Score = (stock_pct_change - QQQ_pct_change) for last 5-min bar
- Rank all stocks by RS_Score every 5 minutes
- Stocks in top 10% of RS_Score = HIGH PRIORITY for IML/ORB watch
```

### Alert Rules
1. **ORB Alert:** Fires at 9:35 when stock meets ALL: above all DMA + bullish 5-min candle + RS_Score > +0.5%
2. **IML Alert:** Fires when stock flushes to within 0.5% of key daily MA + 5-min hammer forming + RS turning positive
3. **Trigger Bar Alert:** End-of-day scan for inside days at key MAs with volume < 50% of 20-day avg
4. **Shakeout Alert:** End-of-day scan for hammer/doji candles at key MAs (lower wick > 2× body)
5. **Extended Warning:** Alert if stock on watchlist moves >8% above 10 EMA in a session (remove from active watch)

---

## Source Videos — Quick Reference

| # | Title | Key Insight | URL |
|---|-------|-------------|-----|
| V1 | Risk Management (MOST IMPORTANT) | Daily loss limits, free rolling, stop discipline | youtu.be/N80ynz_ANOw |
| V2 | Ultimate Trading Station Setup | Multi-monitor setup, ~100 live charts, sector grouping | youtu.be/_7ASUWIzntg |
| V3 | How to QUICKLY Screen for BEST US Stocks | Daily screening workflow, RS filters | youtu.be/nlRNLtpCQnE |
| V4 | Pro Traders Focus on BEST STOCKS | Relative strength is everything, quality > quantity | youtu.be/pNiGa12XnjM |
| V5 | How to Buy Pullbacks in Leading Stocks | Key MA levels, context for pullback entries | youtu.be/e4avexqLdyk |
| V6 | Enter Trades on Pullbacks in HOTTEST Stocks | IML execution detail, tight stops in hot stocks | youtu.be/3J1FeSJaanw |
| V7 | How to IMPROVE Stock Selection & Entries | RS focus, sector ETF use, group theme | youtu.be/29u24VO7JFg |
| V8 | Elite vs Retail Traders | Context thinking, algo awareness, toolbox | youtu.be/zlxHJIno4ic |
| V9 | Enter Like Day Trader, Hold Like Swing | Adapting strategy to market environment | youtu.be/biyzVgOUA70 |
| V10 | Learn My 3 Trading Strategies | Buy Stop Limit + IML + ORB — full detail | youtu.be/lKYtfpsNrGU |
| V11 | Trigger Bar — Billionaire Hedge Fund | Toby Crebel's price contraction/expansion | youtu.be/nKwkf0S8eV0 |
| V12 | Shakeout Demand Tail — Livermore & Wyckoff | Hammer candles at key MAs, timeless pattern | youtu.be/h2RTPNj8H1w |
| V13 | Deliberate Practice (Live Coaching) | 3-question IML framework, free roll method | youtu.be/Lu6Mh-XaGpY |
| V14 | 3 Things to Help Improve Win Rate | Daily context + bullish candle + group theme + intraday RS | youtu.be/fBJPy0QmfCk |
| V15 | Algos Have CHANGED The Market | 70–80% algo volume, V/U shapes, intraday RS as #1 filter | youtu.be/JFifsUsGBlM |

---

*Last updated: February 2026 | Synthesized by Bob from Jack Corsellis's YouTube channel*
