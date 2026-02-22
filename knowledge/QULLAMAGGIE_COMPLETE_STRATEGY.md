# Kristjan Kullamägi (Qullamaggie) — Complete Trading Strategy Reference

> **Research compiled:** February 2026  
> **Primary sources:** qullamaggie.com (official blog & FAQ), Chat With Traders podcast transcript, multiple interviews, Reddit r/qullamaggie, ChartMill documentation, Trading Research Hub  
> **Purpose:** Deep understanding for Ron's trading bot optimization  

---

## Table of Contents

1. [Background & Biography](#background)
2. [Philosophy & Core Beliefs](#philosophy)
3. [The 3 Core Setups](#three-setups)
4. [SETUP 1 — Episodic Pivot (EP)](#episodic-pivot) ← **Most Important**
5. [SETUP 2 — Common Breakout / High Tight Flag](#breakout)
6. [SETUP 3 — Parabolic Short](#parabolic-short)
7. [Stock Universe & Selection Criteria](#stock-universe)
8. [Position Sizing & Risk Management](#position-sizing)
9. [Stop Loss Rules](#stops)
10. [Exit Rules & Profit Taking](#exits)
11. [Market Conditions Filter](#market-conditions)
12. [Tools & Workflow](#tools-workflow)
13. [Qullamaggie's Edge vs. Other Traders](#edge)
14. [Key Quotes (Verbatim)](#quotes)
15. [Performance Stats](#performance)

---

<a name="background"></a>
## 1. Background & Biography

- **Real name:** Kristjan Kullamägi (Estonian origin, lives in Stockholm, Sweden)
- **Twitter/Twitch handle:** @Qullamaggie
- **Started trading:** May 2011 (age ~23), worked as security guard at Nasdaq Stockholm
- **First 2 years:** Blew up accounts 3-4 times, lost $2K–$5K per blowup; traded day-trading micro-caps blindly
- **Transition:** Moved from day trading → swing trading around 2013–2014
- **Education:** Studied Biomedical Laboratory Science at Karolinska Institutet (quit final months to trade)
- **Brokers:** Centerpoint Securities + Interactive Brokers (for short locates)
- **Charting:** TC2000 (primary), eSignal (intraday near open), MarketSmith (EPS/revenue), Koyfin (forward estimates)

### Account Growth Milestones (verified, from his own FAQ):
| Date | Account Value |
|------|--------------|
| 2013 | ~$9,100 |
| 2018 | ~$1.4M |
| July 2019 | ~$4M |
| August 4, 2020 | $17M |
| October 5, 2020 | $22M |
| December 18, 2020 | $29M |
| December 31, 2020 | $34M |
| January 7, 2021 | $39M |
| February 8, 2021 | $59M |
| **March 1, 2021** | **$82M** |

**CAGR 2013–2019: 268% annually.**

---

<a name="philosophy"></a>
## 2. Philosophy & Core Beliefs

### The Staircase Principle
> *"If you study thousands of the biggest winning stocks over the past 100 years they tend to move in stair steps, meaning they will make a 20-50%+ move, pull back and go sideways for a while, then make another move."* — Kristjan

> *"This is how stocks move. They look like stairs. You have a step higher, sideways, step higher, sideways. Your job is to buy at the exact moment that the next step higher is forming."* — Kristjan

### Mastery Over Variety
> *"I trade 3 setups only (and a few variations of those setups)."*  
> *"If you master that one setup you can make tens of millions."*

### Psychology is NOT the Problem
> *"Most trading problems... stem from not having mastered any specific setup. Once you understand a setup in depth you will never have these issues again. Throw away all your trading psychology books. Psychology was never the problem to begin with."*

### Conviction Through Research
- Went through **all 6,000–7,000 US stocks** in TC2000 on the monthly chart — no filters
- Looked for stocks that made big moves (100%+ in a few months, 300% in a year)
- Built an **Evernote database** with thousands of examples across 4 setups
- Used eSignal to pull intraday charts back to the late 1990s
- Used Briefing.com for historical news and catalyst confirmation

### Risk/Reward over Win Rate
> *"It's all about making 5-20+ times your initial risk. You can be wildly profitable with having just a 25-30% win rate, it's all about having small losses and big winners."*

> *"My trading journal at times is mostly a sea of red and then there is a big winner here and there."*

**Typical win rate: ~30%**  
**Reward-to-risk target: 5x to 20x+**

### Fundamentals Matter
> *"I think that if I took fundamentals (i.e. paying attention to the 'fuel') out of my trading, my profitability would drop a lot."*

- Momentum is #1 — but fundamentals are the "rocket fuel"
- Most big multi-year moves are driven by: big earnings growth, hot themes, story stocks
- Individual/group stock action **trumps** everything, including broad market

---

<a name="three-setups"></a>
## 3. The Three Core Setups (Overview)

| Setup | Frequency | Risk/Reward | Best For |
|-------|-----------|-------------|----------|
| **Episodic Pivot (EP)** | Lowest (concentrated 3-4 weeks/quarter) | Highest | Best risk/reward of the three |
| **Common Breakout / HTF** | Most frequent | High | Swing trades lasting weeks–months |
| **Parabolic Short** | Rare | High | Bear sides of parabolic moves |

---

<a name="episodic-pivot"></a>
## 4. SETUP 1 — Episodic Pivot (EP) ⭐ MOST IMPORTANT

### What is an Episodic Pivot?

The term was coined by **Pradeep Bonde (Stockbee)** and adopted/refined by Kristjan.

**Kristjan's exact definition:**
> *"My definition (this may differ from Pradeep's) is a gap up of 10% or more. There has to be massive volume near the open, ideally the stock should trade the average daily volume the first 15-20 minutes or even quicker. Preferably the huge volume is already present in after-hours or pre-market."*

**Conceptual definition:**  
A major news event that **fundamentally changes the long-term prospects and fundamentals of a company or sector**, forcing a complete re-valuation. This is NOT a routine breakout from a base — it's a reset event that creates a new fundamental baseline.

**The science behind it:**  
Post-Earnings-Announcement Drift (PEAD) is the empirical phenomenon where stocks continue to drift in the direction of an earnings surprise for weeks or months after the event. This is studied extensively in finance and is one of the strongest arguments against the Efficient Market Hypothesis.

---

### EP: Qualifying Catalysts

**Ranked by Kristjan's preference:**

1. **Earnings + earnings guidance (most common, most reliable)**
   - Ideally: **triple-digit YoY EPS growth** (100%+)
   - High double-digit (50-99%) works well too
   - Sales/revenue growth: ideally high double/triple digit, but even just high sales growth works
   - Big analyst beat (though many smaller stocks have no analysts)
   - Big guidance raise for future quarters
   - Earnings of less than 5 cents/share excluded (e.g., going from 1c to 2c is 100% but not material)
   - Minimum earnings growth threshold used by Stockbee: **25%** (Kristjan uses higher)
   - Stockbee's working cutoff: **100%+ YoY EPS growth** to filter down to 200-700 stocks per season

2. **Political and regulatory** (e.g., bank stocks, prison stocks when Trump won election)

3. **FDA approvals (biotech-related)**  
   - *"Biotech EPs are the most difficult"* — Kristjan studied biomedicine for 3 years and still finds these hard
   - Use smaller position sizing or avoid if low risk tolerance
   - Both directions (approvals vs. rejections) are explosive

4. **Contracts and partnerships** (e.g., AFRM with AMZN partnership announcement)

5. **Sector EPs** — when a sector is red hot, stocks in that sector can gap and make big moves without any stock-specific news

**To AVOID:** Rumors (buyout rumors, possible regulatory changes, resource discovery rumors). Trade confirmed shifts in fundamentals, not hope.

---

### EP: Volume Requirements

**Exact numbers from Kristjan's own blog:**

- **Average daily volume must be traded in the first 15–20 minutes** (or even quicker)
- Preferably heavy volume already present in **after-hours or pre-market**
- Sometimes on smaller-cap names, big volume comes a few minutes after the open

**Community/Stockbee standards:**
- Minimum **3x average daily volume** by end of day (10x or more is ideal)
- Pre-market scanner filters: stocks up **at least 2% on 50K+ volume** in pre-market
- During-day scan: `c/c1 > 1.04 AND v > 3*avgv50` AND `v >= 300,000`
- Community rule: *"Half of the average daily volume already being traded after the first few minutes"*

**ChartMill/screening standards:**
- Average volume (50-day): at least **300,000 shares/day**
- Volume on EP day: at least **100% higher** than previous trading day (2x minimum)
- Optional stronger filter: dollar volume at least **$10M/day**

---

### EP: Price Gap Requirements

**Kristjan's exact definition:**
- **Gap up of 10% or more** (this is his personal threshold, differs from Stockbee's)
- Stockbee's looser minimum: **8% price spike** as a baseline for smaller traders
- ChartMill basic filter: **at least 5% change on the day** with **at least 2% gap**

---

### EP: Daily/Weekly Chart Prerequisites

**The best EPs come from "neglected" stocks:**

> *"The best EPs are on stocks that have gone sideways for 3-6 months or more."*

Characteristics of the ideal EP candidate:
- Stock has been trading **sideways or declining for 3–6+ months** before the catalyst
- Little volume, little or no analyst coverage (the "neglect" factor)
- No prior anticipation priced in — the move is a **complete surprise**
- Often beaten-down or at multi-year lows before the EP
- *"You want stocks that have things going for them"* — ideally good earnings AND sales growth

**Pre-EP chart pattern implications:**
- Stock that's been consolidating sideways → **highest success rate** (institutions forced to buy from scratch)
- Stock that's already made a big move from a **previous EP** → can work but **failure rate is higher**, move won't be as big
- Kristjan **generally avoids** second/third EP on same stock

**Does the stock need to be in an uptrend?**
- **No strict requirement** — in fact, the BEST EPs often come from beaten-down stocks
- The ideal is a stock that has NOT rallied in anticipation of earnings
- Being in a downtrend or sideways is actually a **positive**, not a negative
- Stocks with no analyst coverage = even better (pure surprise)

---

### EP: Exact Entry Rules

**Kristjan's words:**

> *"I rarely trade in extended hours but prefer to wait for the opening range highs, which means I will wait for the first 1-minute candle to form and closely observe the volume. Sometimes the big volume may come a few minutes after the open on the smaller cap names."*

**Entry sequence:**
1. **Primary entry: 1-minute opening range high break** (after first 1-min candle closes)
2. **Add-on: 5-minute high break** (for more confirmation + more size)
3. **If you miss 1-min and 5-min: buy the 60-minute opening range high** ("No need to be first in")
4. **Can add through the day** if stock is acting well

**Research Article summary of rules:**
- Wait for first 1-minute candle to form, closely observe volume
- If volume is heavy right out of the gate → enter once opening range highs break
- Bought 1-min highs → may also add on 5-min highs
- Missed both → buy 1H opening high
- Can add through day if stock acting well

**Pre-market/AH entry:** Very rare, Kristjan almost never trades extended hours.

---

### EP: Stop Loss Placement

> *"Stop is always at the lows of the day."*  
> *"Make sure your stop is no more than 1x, or maximum 1.5x the average daily range or the average true range."*

**Rules:**
- **Hard stop = Low of Day (LOD)**
- If LOD creates a stop that is wider than **1x–1.5x ATR/ADR**, either:
  - Reduce position size until the dollar risk is acceptable
  - Or skip the trade
- Stop must not exceed **0.5% account risk** (max risk per trade)
- Typical EP stop = very tight because the stock shouldn't revisit the LOD if it's truly a strong EP

**Re-entry rule:**
- If stopped out at LOD, you CAN re-enter if price subsequently **breaks the previous high of day (HOD)** on good volume
- Not guaranteed to work, but it's a valid secondary entry

---

### EP: Trailing Stop & Exit Rules

**Initial trailing mechanism:** 10-day or 20-day SMA (simple moving average) on the daily chart

> *"We will use either the 10 day simple moving average, or the 20 day simple moving average as a trailing soft stop."*

**Which MA to use:**
- **10-day SMA:** Better for faster-moving, higher ADR stocks (more volatile, shorter holds)
- **20-day SMA:** Better for slower-moving stocks (longer holds)
- **50-day SMA:** For investors who want to hold for many months (much longer-term)

**Exit trigger:**
- **"Soft stop"** — only exit if price is going to **CLOSE** below the MA, not just touch it intraday
- Give a little wiggle room — use a "loose" 10-SMA if price is right on/near the line at close
- Stay in as long as possible without adding too much additional risk

**Profit-taking sequence (from interviews):**
1. After 3–5 days if trade is profitable: **sell 1/3 to 1/2** of the position
2. Move remaining stop to **breakeven** (or entry price)
3. Trail the remainder with the 10- or 20-day MA until close below it

**Historical EP returns (community examples):**
- AMBA: trailing 10ma = ~24%, trailing 20ma = ~28%
- DOCS: trailing 10ma loose = ~55%, trailing 20ma = ~45%
- TASK: trailing 10ma = ~85%, trailing 20ma = ~94%
- UPST: trailing 10ma = ~70%, trailing 20ma = ~65%
- TEAM: trailing 10ma = ~27%, trailing 20ma = ~24%

---

### EP: Timing & Frequency

- EPs **mostly occur during concentrated 3–4 week windows each quarter** (earnings season)
- Quarterly earnings seasons: Jan–Feb, Apr–May, Jul–Aug, Oct–Nov
- In a typical earnings season: **20–25 opportunities** (when market is normal)
- When market expectations are low after corrections: **50–100 opportunities**
- Even in bear markets, EPs can work on individual stocks

> *"EP is the most infrequent (meaning the least amount of signals and noise), the one you can get the best risk/reward, and they mostly occur during a concentrated period of 3-4 weeks every quarter, meaning as a working person this makes the ultimate setup to trade."*

---

### EP vs. Regular Breakout: Key Differences

| Feature | Episodic Pivot (EP) | Regular Breakout |
|---------|---------------------|-----------------|
| **Catalyst** | Major external news event (earnings, FDA, etc.) | Technical pattern completion |
| **Prior chart** | Sideways/declining for months (preferred) | Already in uptrend; building a base |
| **Gap required** | Yes — 10%+ mandatory | No gap required |
| **Volume** | Extreme — trade full ADV in first 15-20 min | Elevated vs. average, but not extreme |
| **Entry** | Opening range high (1-min/5-min candle) | Breakout above consolidation high |
| **Stop** | Low of the day | Near-term pivot low or ATR-based |
| **Timing** | Intraday (morning of catalyst day) | Can be end of day or next day |
| **Chart base prerequisite** | NOT required (neglected stocks preferred) | YES — needs a proper base/consolidation |
| **Frequency** | Concentrated 3-4 weeks/quarter | More frequent year-round |
| **Expected move** | Often 50-300%+ in following weeks/months | 20-100% in following weeks |
| **What makes it special** | Fundamentals completely change overnight | Technical continuation of existing trend |
| **Fundamental driver** | Triple-digit earnings growth, regulatory shift | Strong existing momentum, relative strength |

---

### EP: Specific Examples Kristjan Has Discussed

1. **AFRM (Affirm)** — Two early EPs: first a partnership with AMZN, second was earnings. Both initially stopped him out for losses before the big move. *"Frustrating."* Illustrates that even good EP setups can stop out before the big move.

2. **TVIX short (March 2020)** — $1.7M gain → bounced late day → ended +$1.3M (not an EP long, but relevant to discipline)

3. **Tesla (TSLA) May 2020** — flag breakout, 20x risk/reward

4. **Post-9/11 bomb detection company** — *"One of my biggest EP trades was on a stock which had an EP on a day where only 20-30 stocks were up and everything was crashing post the Sept 11 market swoon. It was a company making bomb detection equipment for airports. It went up over 70 times in next 6-9 months and was finally bought by GE."* — Stockbee (Pradeep Bonde)

5. **AMBA, DOCS, TASK, UPST, TEAM** — Recent community-documented examples with exact return figures above

---

### EP: Scanning/Finding Workflow

**Pre-market (from 7–8 AM):**
- IB scanner: Top % gainers with volume > 50K
- Trade Ideas: Biggest gainers + Most upside momentum
- TheFlyOnTheWall for news catalyst
- Earnings Whisper (after-market guidance alerts)

**Pre-open checklist:**
- Is there a significant earnings release? Check Briefing.com, IBD, MarketSmith
- Is the gap ≥ 10%?
- Is volume building significantly in pre-market?
- What was the catalyst? Is it a genuine fundamental change or just a rumor?
- Was the stock "neglected" (sideways for months)?

**At open:**
- Monitor first 1-minute candle closely
- Check: Is volume extreme? (Aim for full ADV in first 15-20 min)
- If yes → enter above 1-min high
- If volume not yet confirming → wait for 5-min or 60-min range

---

<a name="breakout"></a>
## 5. SETUP 2 — Common Breakout / High Tight Flag (HTF)

### The Core Concept

> *"If you could only trade one setup, it should be the high-tight flag. You're going to make so much money you don't even know what to do."* — Kristjan

This is the most taught and most frequently traded setup. Based on the principle that stocks move in staircase patterns: big move → consolidation → big move → consolidation.

### High Tight Flag (HTF): Exact Definition

**The Flagpole (required pre-breakout move):**
- Stock rises **30–100%+** within the past **1–3 months** (sometimes up to 12 weeks)
- This move can last a few days to a few weeks
- The bigger and faster the move, the better the HTF

**The Flag/Consolidation (base building):**
- After the initial surge, the stock pulls back and consolidates **2–8 weeks**
- Retracement: **no more than 15–25%** from the peak
- Volume during consolidation should **decrease/dry up** (supply exhausted)
- Price should form **higher lows** and **tightening range**
- Stock "surfs" above rising 10-day and 20-day moving averages
- 50-day MA is not too far behind (rising, providing support context)
- The tighter the consolidation, the better (VCP — Volatility Contraction Pattern)

**Classic HTF by O'Neil's definition:**
- 100%+ gain in flagpole in 4–8 weeks
- Consolidation <25% retracement over 3–5 weeks

**Kristjan's looser version:**
- 30–100%+ gain acceptable
- 2–8 week consolidation
- Price above 10-day AND 20-day SMA during consolidation

---

### Breakout Entry Rules

**Entry trigger:**
- Buy as the stock **breaks above the consolidation high** (the resistance level at the top of the base)
- Use a **buy stop or market order** — not limit orders (*"Limit orders are for people who want to miss a good breakout"* — Kristjan)
- Can enter **during the day** as the breakout happens (don't wait for daily close)
- **Volume confirmation** is critical: breakout candle should have notably higher volume than consolidation

**Intraday entry approach:**
- Kristjan uses intraday charts (eSignal) near market open for entries
- He is on the screens from ~1 PM Stockholm time (market pre-open US)
- Full attention from 3:30 PM Stockholm (9:30 AM ET, market open)

**Downward trendline breakout (variation):**
- Within the consolidation, sometimes a descending trendline forms
- Breaking **above that trendline** on increased volume = early entry signal
- This is an "early" entry before the full base breakout

---

### Breakout: Stop Placement

- Initial stop: **low of the breakout day** (similar to EP)
- Stop must be within **1x ATR of entry** (never more than 1x–1.5x ATR/ADR from entry)
- *"It's all about finding tight, high probability areas to enter so you can have high risk/reward on your trades."*
- If stop would be too wide relative to ATR → reduce position size OR skip the trade

---

### Breakout: Exit/Trailing Rules

**Same as EP trailing mechanism:**
- After 3–5 days if profitable: sell **1/3 to 1/2** of position
- Move stop to **breakeven**
- Trail remainder with **10-day or 20-day SMA**
- Exit on **close below** the chosen MA (not intraday touch)

**Which MA:**
- 10-day: faster-moving stocks, shorter holds
- 20-day: slower-moving stocks
- For big winners held weeks/months: some use 50-day as trail

---

### Pullback Entries (Secondary/Add Entries)

After the initial breakout move:
- Kristjan also looks for **pullbacks to support levels** (original breakout point or significant MAs)
- These pullbacks should occur on **lower volume** (indicating a normal pause, not distribution)
- Ideal re-entry: when price holds at the 10-day or 20-day MA and bounces

---

### Breakout: Additional Patterns Mentioned

- **Flat channels** (horizontal consolidation)
- **Symmetrical triangles**
- **Descending triangles** (if within an overall uptrend)
- **Flags** (shorter consolidation after a quick spike)

---

<a name="parabolic-short"></a>
## 6. SETUP 3 — Parabolic Short

This is the most complex and riskiest setup. Kristjan's biggest losses often come from short selling.

### Concept
Stocks that advance in unsustainable parabolic fashion eventually collapse violently.

### Entry Criteria
- Stock has been in a **steep, parabolic advance** (nearly vertical price action)
- Signs of **momentum exhaustion**: volume declining on new highs, bearish divergence
- Look for **clear reversal signal**: significant break below a key MA, or confirmed bearish reversal pattern

### Short Entry
- Wait for clear reversal before initiating short
- Can look for a confirmed break below key moving average
- Or a confirmed bearish reversal candle pattern

### "Parabolic Washout Long" (Reverse Setup)
When a parabolic short has already collapsed 50–60%+ in a few days, there's a long opportunity:
> *"Any time a successful parabolic short goes down 50-60%+ in a few days, that's the premise for the long setup. Entry is opening range highs or the first green 5-minute candle or any range break to the upside."*

### Warning
> *"I usually have my biggest losses when I short things."*  
50% drawdown in 2014 was primarily from short positions.

---

<a name="stock-universe"></a>
## 7. Stock Universe & Selection Criteria

### Building a Master Stock List

**Step 1 — Relative Strength Scan:**
- Track highest performers over **1 month, 3 months, 6 months**
- These are the stocks showing superior relative strength
- Sort by RS Score (1-month RS first priority for breakout timing)

**Step 2 — Scan filters (typical community/recommended settings):**

| Filter | Minimum |
|--------|---------|
| Price | > $5 (some use > $3) |
| Average daily volume | > 300,000 shares |
| Average dollar volume | > $5M–$10M/day |
| ADR (20-day) | > 3%–5% (Kristjan likes > 3.5%) |
| Market cap | > $50M (some use $100M+) |
| Price vs. MAs | Above 50-day EMA and/or 200-day EMA |
| % gain (1 month) | > 25%+ to qualify for HTF master list |

**Optional refinement filters:**
- Float: Under 50M shares preferred (more explosive moves)
- Short interest: >10% (potential squeeze amplifier)
- Institutional ownership: At least 5–10% (credibility)
- Sector: Focus on highest-performing sectors

**For EP specifically:**
- No need for stock to be in uptrend (neglected/sideways preferred)
- Earnings catalyst in the last week
- Gap up ≥ 10% on the day
- Volume ≥ 100% above previous day

### What Kristjan Actually Does
1. Starts day at ~8–9 AM (Stockholm time) scanning in bed
2. Pre-market: checks portfolio for notable movers
3. During earnings season from 14:00–14:30 Stockholm: checks for earnings winners gapping up
4. 15:00 (9:00 ET): full pre-market prep, big gappers, checks catalysts
5. 15:30 (9:30 ET): market open — active trading

### Stock Types Kristjan Favors
- **Growth stocks** with triple-digit EPS and sales growth
- **Theme stocks** (lithium, AI, biotech sector plays) even without earnings
- **Smaller-cap names** (more explosive but check liquidity vs. account size)
- **Stocks up 25%+ in past month** as base for breakout watchlist

---

<a name="position-sizing"></a>
## 8. Position Sizing & Risk Management

### The Core Rules (from FAQ and interviews)

**Risk per trade:**
> *"Depends on the liquidity of the stock and conviction on the trade. Most of the time 0.3-0.5%. Rarely more than 1%."*

- Small account (under a few million): 0.5%–1.5% risk per trade
- Larger account (tens of millions): 0.25%–0.5%, rarely up to 1%
- Early Kristjan (very small account): risked more *"but honestly I had not a great grasp of the concept risk and position sizing"*

**Position size:**
> *"Generally 5%–25% with most being around 10-15%. Depends on liquidity of the stock and conviction on the trade and overall riskiness of the stock."*

- Minimum position: 10% of account (for EP swing trades — community recommendation)
- Maximum single position: **30% of account** (hard cap)
- Never more than 30% of account in any single stock overnight

**Position Size Calculation:**
1. Determine entry price and stop price (e.g., $10 entry, $9.50 stop = $0.50 risk/share)
2. Dollar risk = Account × Risk% (e.g., $100K × 1% = $1,000)
3. Shares = Dollar Risk ÷ Per-Share Risk = $1,000 ÷ $0.50 = 2,000 shares
4. Position size = 2,000 shares × $10 = $20,000 (20% of account — within 30% cap)
5. If calculation exceeds 30% cap → reduce to 30% maximum regardless

**Portfolio concentration:**
- At times during peak periods: multiple positions totaling ~100% of account
- This is acceptable because each individual position risk is small (0.3-1%)
- The overall risk exposure is managed through stop losses, not through cash reserves

### When to Size Up
- Strong conviction (clear catalyst + good fundamentals + perfect chart)
- High liquidity (can get in/out without major slippage)
- Strong market environment (breadth expanding, many setups working)

### When to Size Down
- Low liquidity stocks
- Biotech/FDA plays (high binary risk)
- Uncertain market conditions
- After a drawdown (reduce size, rebuild confidence)

---

<a name="stops"></a>
## 9. Stop Loss Rules

### Type of Stop Orders
> *"Both. When a stock is close to my stop I use hard stops so I don't have to watch it constantly. I always use market stops, never limit stops."*

- Hard stops (auto-execute) when near stop level
- Market orders for stops, never limit stops (ensures execution)

### Initial Stop Placement

**For EP:**
- Low of the day (LOD)
- Must be ≤ 1x–1.5x ATR from entry

**For Breakout:**
- Low of the breakout day
- Or just below the consolidation support
- Must be ≤ 1x ATR from entry

**ATR/ADR Rule:**
> *"Make sure your stop is no more than 1x, or maximum 1.5x the average daily range or the average true range."*

- If stop is too wide: reduce position size proportionally
- If stop is impossibly wide: skip the trade

### Stop Management

1. **Initial stop:** LOD or base low
2. **After 3–5 days if profitable:** Move stop to breakeven
3. **Trailing stop:** 10-day or 20-day SMA (only exit on CLOSE below, not intraday touch)
4. **Loose trailing:** Give extra wiggle room if price is barely below MA at close

### Community Clarification on "Half ATR" Stop
When Kristjan says he likes a stop that is *half* of the ATR, he got an excellent early entry (e.g., bought near the open low of the EP day, so the LOD is only 0.5x ATR away). This is an ideal scenario, not always achievable.

---

<a name="exits"></a>
## 10. Exit Rules & Profit Taking

### General Exit Framework

**Rule 1 — Partial Exit Early:**
- After **3–5 days** in a profitable trade: sell **1/3 to 1/2** of the position
- Move remaining stop to **breakeven**
- This is "taking money off the table" to reduce risk

**Rule 2 — Trail with Moving Average:**
- Remaining position: trail with 10-day or 20-day SMA
- Exit on **close below** the MA (not intraday)
- *"Soft stop"* — use discretion if barely below at close

**Rule 3 — Add on Strength:**
- Can add to position through the day if stock acting well (especially on EP day)
- Pullbacks to 10-day or 20-day MA on light volume = re-entry/add points

### When NOT to Trail and Just Exit
- If stock **closes very far below the MA** (not just touching)
- If there's a **clear distribution day** (high volume reversal)
- If a **negative catalyst** hits (earnings miss, guidance cut, regulatory issue)

### The 10-Day vs. 20-Day MA Choice

- **10-day:** Tighter trail, exits sooner, gives back less profit, but gets stopped out more often on normal volatility
- **20-day:** Looser trail, holds longer, can capture more of the move
- Stock-specific: Use 10-day for high ADR stocks (> 5-6% ADR), 20-day for lower ADR

### Not Selling Before Earnings
> From FAQ Q&A: If already in a trade for several weeks and earnings are coming, Kristjan sometimes reduces position or hedges before earnings to avoid binary risk. But if the trade was entered recently and earnings are far away, holds normally.

---

<a name="market-conditions"></a>
## 11. Market Conditions Filter

### Kristjan's Approach to Broad Market

> *"individual/group stock action trumps all"*

- Does NOT rely heavily on SPY/QQQ direction
- Monitors breadth and overall market conditions, but stock action is primary signal
- If individual stocks are setting up well and breaking out, that's the green light regardless of what indices are doing

### When He Reduces Activity
- When breakouts are failing repeatedly → market not conducive → reduce size/exposure
- When most setups are not following through → step back
- High VIX / very volatile markets → breakouts tend to fail more
  - *"Have you found that your breakout setup works much better when VIX/volatility is low?"* was asked in the 3 Setups post, implying this is a known factor

### Drawdown Management
> *"I try to contain [drawdowns] at 15-20%, which happen a few times per year."*

- Biggest drawdown: **50% in 2014** (primarily from short positions)
- When in drawdown: decrease position sizes, rebuild confidence
- *"Decrease size until you get confidence in your setups and sell rules"*

---

<a name="tools-workflow"></a>
## 12. Tools & Workflow

### Charting & Screening
- **TC2000** — Primary charting and scanning (streams on this)
- **eSignal** — Intraday charts near the open (not every day)
- **TC2000 / Sterling Trader** — Order entry and execution

### Fundamental Research
- **MarketSmith** — EPS/revenue history, float, fund holdings, earnings trends
- **Koyfin** — Forward EPS/revenue estimates for next few years (visual)
- **Seeking Alpha** — Reading company news and earnings reports
- **TheFly (TheFlyOnTheWall)** — Real-time news, earnings reports

### Scanning for EPs
- **IB Scanner** — Top % gainers, volume >50K (pre-market from 7 AM)
- **Trade Ideas** — Biggest gainers + Most upside momentum scanners
- **Briefing.com** — Earnings calendar (only shows back ~5 years now)
- **Earnings Whisper** — After-market earnings guidance notifications
- WSJ page — After-market close price gainers

### Broker
- **Centerpoint Securities** — Primary (good short locates)
- **Interactive Brokers** — Secondary

### Hardware
- 5 monitors
- Left: 27" 1440p Asus gaming (TC2000 for streaming)
- Middle: 2× 34" 1440p Dell widescreen (TC2000 primary)
- Right: 14" 4K laptop (Sterling Trader + IB on separate desktops)
- Upper right: 42" 4K Dell (eSignal intraday at open)

---

<a name="edge"></a>
## 13. What Makes Qullamaggie Unique vs. Other Traders

### 1. Depth of Pattern Study
Most traders skim charts. Kristjan went through **every single US stock** (~6,000–7,000) manually in TC2000:
- Monthly charts first: looking for any stock that ever made a big move
- Then zoomed in on those stocks on intraday (eSignal) to find the exact EP/breakout point
- Cross-referenced with news at Briefing.com and SEC filings
- Built an **Evernote database of thousands of historical examples**
- Studied patterns back to the **late 1800s and early 1900s** — confirmed same patterns exist

### 2. Mastery of Variations
Most traders know the *general* concept of breakouts. Kristjan knows:
- **Dozens of variations** of each setup
- **Exactly which variations work** in which market conditions
- **Exactly which variations fail** and under what circumstances
This eliminates second-guessing and hesitation

### 3. Scarcity / Focus
> *"I trade 3 setups only (and a few variations)."*
- Not constantly searching for new setups
- Maximum focus on mastering what already works
- Avoids noise and distractions (no CNBC, no financial news media)

### 4. The "Fuel" Concept — Fundamentals as Confirmation
Unlike pure technical traders:
- Always checks fundamentals behind big moves
- Triple-digit earnings growth = highest conviction
- This is his "rocket fuel" concept: technicals tell you WHEN, fundamentals tell you WHY the move has legs
- Knowing the WHY allows him to trade with more size and hold longer

### 5. Episodic Pivots at Scale
- EP setup occurs in a concentrated window (3-4 weeks/quarter) → allows intense focus
- Lower signal count = higher quality filter (less noise)
- Has made *"several tens of millions"* from EPs alone in recent years
- Most retail traders avoid buying stocks that have already gapped up 10–15%+ (psychological barrier) → this is exactly where the edge is

### 6. Scalability Design
- Deliberately moved away from day trading micro-caps because it doesn't scale
- Swing trading larger, more liquid stocks scales to $100M+
- *"You don't have to be at the screens non-stop, in fact, you can do other stuff for majority of the trading day."*

### 7. Conviction Through Self-Verification
> *"Every time you come across a setup that someone claims is profitable, you have to confirm that for yourself."*
- Never trades a setup he hasn't personally verified through historical analysis
- Built his own database rather than relying on others' backtests
- This conviction allows him to hold through drawdowns and add size on conviction

### 8. Short Locates
> *"I have access to very good (and sometimes very expensive) locates through my brokers where most other retail brokers do not."*
- Uses Centerpoint Securities for short selling access
- Most retail traders can't access the same stocks for shorting

### 9. Mindset on Options
> *"Avoid. Don't touch unless you've made a few million trading stocks... If the fail rate for stock traders is 95%+, the fail rate for options and CFD traders are 99%."*
- Focuses exclusively on stock long/short
- Avoids leverage products that most retail traders lose money on

### 10. Influenced By (His Reading List — "MUST READ all of them"):
1. *Reminiscences of a Stock Operator* — Edwin Lefévre
2. *How to Make Money in Stocks* — William O'Neil (CANSLIM)
3. *Stock Market Wizards* series (4-5 books) — Jack Schwager
4. *How I Made $2,000,000 in the Stock Market* — Nicolas Darvas
5. *Trade Like a Stock Market Wizard & Trade Like a Champion* — Mark Minervini

**Key mentor:** Pradeep Bonde (Stockbee) — gave Kristjan the EP and other setup ideas

---

<a name="quotes"></a>
## 14. Key Verbatim Quotes

**On EP:**
> *"What is an EP? My definition (this may differ from Pradeeps) is a gap up of 10% or more. There has to be massive volume near the open, ideally the stock should trade the average daily volume the first 15-20 minutes or even quicker."*

> *"The best EPs are on stocks ones that have gone sideways for 3-6 months or more. Many times you get EP on stocks that have already made a big move from a previous EP and these can work but the failure rate is higher and the move probably won't be as big."*

> *"EP is the most infrequent (meaning the least amount of signals and noise), the one you can get the best risk/reward, and they mostly occur during a concentrated period of 3-4 weeks every quarter."*

> *"The fundamental logic for an EP is news that catches the market off guard and forces a revaluation of the stock. Also called rocket fuel. Remember, when institutions buy, they don't buy in one day. It can take many months for them to get to their desired allocation."*

> *"I have personally found most success in earnings EP as they are easy to find and easy to understand. Biotech EPs are the most difficult and I studied biomedicine for 3 years…"*

**On breakout:**
> *"If you could only trade one setup, it should be the high-tight flag."*

> *"It's pretty much flat channels, symmetrical and descending triangles."*

**On risk/reward:**
> *"It's all about making 5-20+ times your initial risk. You can be wildly profitable with having just a 25-30% win rate."*

> *"My trading journal at times is mostly a sea of red and then there is a big winner here and there."*

**On mastery:**
> *"Most trading problems like issues with deciding and obeying to a stop without hesitation, entries, profit taking, discipline (whatever this overused word means) and overall lack of profitability and consistency stem from not having mastered any specific setup. Once you understand a setup in depth you will never have these issues again."*

> *"The first million is a bitch. Getting to $100M is just doing the same thing over and over again + some good bull years."*

> *"I spent THOUSANDS of hours looking at big winning stocks over the past 100 years and figured out the patterns that happen over and over again and what fuels those big moves."*

**On scalability:**
> *"I realized when stocks make big moves it usually takes weeks and months. Why daytrade when you can try to catch big moves instead? Much less work for more money AND more scalable."*

**On order types:**
> *"Limit orders are for people who want to miss a good breakout."*

**On options/CFDs:**
> *"It's like poison. Avoid."*

---

<a name="performance"></a>
## 15. Performance Stats

| Metric | Value |
|--------|-------|
| CAGR 2013–2019 | **268%** |
| 2019 return | **25%** (his worst documented year) |
| Biggest yearly drawdown | **50% in 2014** (mostly from shorts) |
| Typical monthly drawdown | 15–20% a few times per year |
| Win rate | ~30% |
| Reward-to-risk multiple | 5x–20x+ |
| Typical risk per trade | 0.3%–0.5% (rarely up to 1%) |
| Position size range | 5%–25% of account (most at 10–15%) |
| Peak single position | 30% max |

---

## Quick Reference: EP Checklist for Trading Bot

```
EPISODIC PIVOT SIGNAL CHECKLIST
================================
☐ 1. GAP: Price gap ≥ 10% from prior close
☐ 2. CATALYST: Earnings release? Major news? (NOT rumors)
☐ 3. FUNDAMENTALS: EPS growth ideally 100%+ YoY (50%+ acceptable)
☐ 4. VOLUME (pre-market): Significant volume already in AH/PM
☐ 5. VOLUME (opening): Trades full ADV in first 15-20 minutes
☐ 6. VOLUME (daily): End of day ≥ 3x average daily volume (aim for 5-10x)
☐ 7. PRIOR CHART: Ideally sideways/declining 3-6+ months before EP
☐ 8. NOT a 2nd/3rd EP on same stock (higher failure rate)
☐ 9. ENTRY: Buy 1-min opening range high break
☐ 10. ADD: Can add at 5-min high or 1H high
☐ 11. STOP: At Low of Day — must be ≤ 1.0–1.5x ATR from entry
☐ 12. RISK: Max 0.5% account risk (1% absolute max)
☐ 13. SIZE: Max 30% of account in single position
☐ 14. EXIT PARTIAL: Sell 1/3–1/2 after 3–5 profitable days → move stop to BE
☐ 15. TRAIL: Use 10-day SMA (fast stocks) or 20-day SMA (slower stocks)
☐ 16. FINAL EXIT: Close below trailing MA (not intraday, must be close)
```

```
BREAKOUT SIGNAL CHECKLIST
==========================
☐ 1. PRIOR MOVE: Stock up 30–100%+ in past 1–3 months (flagpole)
☐ 2. BASE: Orderly pullback/consolidation 2–8 weeks
☐ 3. RETRACEMENT: <15–25% from high during consolidation
☐ 4. VOLUME BASE: Volume drying up during consolidation (supply exhausted)
☐ 5. MAs: Price above rising 10-day and 20-day SMA during consolidation
☐ 6. PATTERN: Higher lows, tightening range in base (VCP)
☐ 7. ENTRY: Buy as price breaks above consolidation high
☐ 8. VOLUME BREAKOUT: Higher volume on breakout day vs. consolidation
☐ 9. ORDER TYPE: Market order (not limit)
☐ 10. STOP: Low of breakout day, must be ≤ 1x ATR
☐ 11. RISK: Same 0.3–0.5% account risk per trade
☐ 12. SIZE: 10–15% of account (max 30%)
☐ 13. EARLY SCALE: Sell 1/3–1/2 after 3–5 days profitable → move stop to BE
☐ 14. TRAIL: 10-day or 20-day SMA, exit on daily close below
```

---

## Sources

- [qullamaggie.com — 3 Timeless Setups](https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/) (primary)
- [qullamaggie.com — How to Master EP](https://qullamaggie.com/how-to-master-a-setup-episodic-pivots/) (primary)
- [qullamaggie.com — FAQ](https://qullamaggie.com/faq/) (primary)
- [Reddit r/qullamaggie — EP Setup Explained](https://www.reddit.com/r/qullamaggie/comments/qgg00i/episodic_pivots_setup_explained/)
- [ChartMill — Episodic Pivot Screening Guide](https://www.chartmill.com/documentation/stock-screener/technical-analysis-trading-strategies/494-Mastering-the-Qullamaggie-Episodic-Pivot-Setup-A-Flexible-Stock-Screening-Approach)
- [Trading Research Hub — Chat With Traders Transcript](https://tradingresourcehub.substack.com/p/qullamaggie-chat-with-traders-reimagined-transcript)
- [Trading Research Hub — EP Research #44](https://www.tradingresearchub.com/p/research-article-44-kristjan-kullamagis)
- [qullamaggie.net — Stockbee on Trading EPs](https://qullamaggie.net/stockbee-on-trading-episodic-pivots/)
- [FinancialWisdomTV — Kristjan Strategy Article](https://www.financialwisdomtv.com/post/kristjan-qullamaggie-multi-millionaire-stock-trader-discloses-his-winning-strategy)
