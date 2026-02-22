# Jack Corsellis — Complete Strategy Reference

> **Source:** 9 YouTube videos transcribed + analysed, January–February 2026  
> Videos: INMERELO, Trigger Bar, Blueprint 1–3/12, ORB Setup, 2 Favourite Setups 2026, Best Breakouts do THIS, Risk Management

---

## 1. Stock Selection (Universe Filters)

Jack trades **three tiers** of stocks. The more boxes a stock ticks, the better.

---

### Tier 1 — True Market Leaders (TMLs) — CAN SLIM style

Based on William O'Neil's methodology + Jack's additions:

| Filter | Requirement |
|--------|-------------|
| **Earnings (EPS)** | Annual EPS at or near all-time highs; quarterly EPS accelerating YoY; ideally 3 quarters of +25–100%+ growth |
| **Sales** | Quarterly sales accelerating YoY; ideally +20–25%+ growth |
| **Forward estimates** | Forward guidance raised; estimates in all-time high territory |
| **New product/market** | New global product, huge total addressable market, or company entering new geography |
| **Institutional sponsorship** | High-quality institutional ownership and increasing sponsorship |
| **Liquidity** | 50-day dollar volume ≥ $50M (prefer $100M–$1B+) |
| **Relative Strength line** | RS line trending up sharply, ideally making new 52-week highs |
| **ADR%** | TMLs typically 2.5–5% 20-day ADR % (can spike higher in volatile markets) |
| **Short interest** | High short interest is a PLUS for TMLs: >20% of float = good; >30% = very good; >40% = exceptional potential for short squeeze |
| **Polarizing story** | Polarizing CEO or concept = high public attention, high short interest |

> **Jack's quote:** *"It is earnings and expectations of future earnings that really propel a share price higher."* — Darvis + Ben Graham framing  
> *"In the short term the market is a voting machine. In the long term it's a weighing machine."*

---

### Tier 2 — Momentum Leaders

| Filter | Requirement |
|--------|-------------|
| **20-day ADR%** | **Minimum 3%**, prefer 4–8%+; ideally ≥3× the SPY's current ADR (~1%) |
| **Liquidity** | 50-day dollar volume ≥ $100M (sometimes OK at $50–75M) |
| **Moves and trends well** | Stock shows smooth staircasing pattern; not choppy or sideways-only |
| **Character** | Study how EACH stock likes to move: which MA does it bounce from? How extended does it get from its 10-day EMA before pulling back? |
| **RS ranking** | High short-term RS ranking (1-week, 1-month, 3-month) has turned up sharply |
| **ADR examples** | Rocket Lab: 7.81%; PLTR/Robinhood: ~4–5% normal, up to 7–8% in volatile periods |

---

### Tier 3 — Group/Theme Leaders

| Filter | Requirement |
|--------|-------------|
| **Group ETF** | Group/theme ETF must be in phase 2 uptrend OR breaking out of phase 1 base |
| **RS line of ETF** | ETF relative strength line turning up, ideally making 52-week highs |
| **Group confirmation** | Multiple stocks in same group setting up simultaneously = high conviction |
| **Avoid** | Groups where ETF RS line is at 52-week LOWS → no interest, zero exposure |
| **Rotation awareness** | Relative strength is transitory; exit as group rolls over |

> *"The money doesn't disappear. The money moves. Follow the relative strength."*

---

### Stock Character Study (Critical for Bot)

Before trading any stock, study its history:
1. Which key daily MA does it like to bounce from? (10 EMA, 21 EMA, 50 SMA?)
2. How far (%) does it extend from its 10-day EMA before pulling back? (e.g. APLD: avg ~30% extension before pullback)
3. Does it like Trigger Bars? IMLs? ORBs? (or does it tend to gap through setups?)
4. When it has big days, how large are they relative to 20-day ADR%? (e.g. FLNC: ~13–18% on big days)

---

## 2. Setup Types

### A. INMERELO (IML — Intraday EMA Reclaim + Low [and] Overshoot)

The IMMERELO is the #1 intraday setup. It occurs when a **leading stock shows intraday relative strength** and then reclaims its 5-minute 6 EMA while the indexes are weak.

#### Pre-conditions (Before IML Can Form)

1. Stock is a momentum leader or TML with high ADR%
2. Stock is near key daily MAs on the daily chart (10 EMA, 21 EMA, or 50 SMA)
3. Stock has been showing **relative strength on multiple time frames**:
   - Daily chart: stock outperforming SPY over recent sessions
   - Intraday: stock near HIGH OF DAY while indexes are near LOW OF DAY
4. MACD (custom settings: 6, 20, 9) is turning positive on 5-minute chart
5. Stock holds or is above the 5-min 6 EMA when indexes are below theirs

#### IML Setup Identification

The IML forms when:
1. **Indexes (SPY/QQQ) are weak** — typically making a new low of day, or in a 15-minute downtrend (3 consecutive red 5-min bars)
2. **The stock is showing strength IN THE FACE of that weakness** — stock near high of day, or trending up while index is down
3. **The specific candle**: A 5-minute bar that:
   - Reclaims the 5-minute 6 EMA from below
   - Closes near the HIGH of the bar (strong close)
   - MACD is turning positive (custom: 6, 20, 9)
   - Ideally: volume increases on the reclaim bar
4. **IML indicator** turns green when: 5-min 6 EMA reclaim + MACD going positive (with ARVal settings)

> Jack: *"The 5-minute 6 EMA is my favorite moving average intraday to ride these."*

#### Entry

- **Entry price**: Through the HIGH of the IML (reclaim) candle — use a buy stop limit
- **NOT at the candle close** — wait for confirmation via the high being taken out
- Entry happens ideally as the index is momentarily easing (e.g. spy stops going down for just 30–60 seconds)

#### Stop Loss

Two options (choose based on context):
1. **Tight stop**: Below the LOW of the IML reclaim candle (~1.5% risk)
2. **Wide stop**: Below the LOW OF DAY (~3% risk)

> Rule: Stop loss should be **≤ 1/3 of the 20-day ADR%**. If ADR = 9%, stop should be ≤ 3%.

#### Exit Rules

Hold the position as long as the stock is ABOVE the 5-minute 6 EMA.

Exit signals (in order of urgency):
1. **Back-to-back closes below the 5-min 6 EMA** = EXIT (primary rule)
2. **Stock has moved ≥ 1× its 20-day ADR%** (low to high, excluding gap) = start watching for supply shoot
3. **Supply shoot** (long upper wick) at or above the 20-day ADR% level = danger signal, tighten stop or exit
4. **MACD turns bearish on 5-min chart** AND closes below 5-min 6 EMA = EXIT

> *"The stronger a stock is, the more I want to hold it."*  
> *"When a stock is as strong as Intel [example], those are the ones I want to hold for a swing."*

#### Key IMMERELO Confirmation Signals

- Stock makes new HIGH OF DAY while index makes new LOW OF DAY = very strong (basketball held underwater)
- Multiple stocks in same group doing IML simultaneously = high conviction
- ONDS example: went up 12% vs 11% ADR → supply shoot → exit. Did same thing next session at same time (10:00–10:05 ET)
- *"These setups are carbon copies of each other"* — same pattern repeats daily

---

### B. Trigger Bar Breakout (Swing Trade Setup)

A trigger bar is a **low volume, tight range bar (often an inside bar) that forms around one or more key daily moving averages** in leading stocks.

#### Definition

> Jack's exact definition: *"Generally speaking, trigger bars are low volume inside days that appear around one or more key daily moving averages."*

Key properties:
- **Low volume** = supply is drying up (sellers exhausted)
- **Tight range / inside bar** = period of price contraction (→ expansion follows)
- **Around key daily MAs**: 10-day EMA, 21-day EMA, 50-day SMA, or 65-day EMA
- Close ideally near the HIGH of the bar (stronger = better)
- Does NOT have to be a perfect inside bar — just very tight range

#### Pre-conditions

1. Stock is in a phase 2 uptrend (staircase pattern: up → pull back → up)
2. Stock is a momentum leader or TML (ideally ADR% >4%)
3. Daily chart shows stock near key MA(s) after a pullback
4. Daily volume on the trigger bar bar is LOW (drying up = best signal)
5. Ascending triangle or higher lows in the base = extra quality
6. Group confirmation: other stocks in the same theme also forming trigger bars

#### The Staircase Pattern (Best Trigger Bars)

Best trigger bars form in stocks that:
1. Rally hard, pull back to 10-day EMA → inside bar → rally again
2. Rally hard, pull back to 21-day EMA → inside bar → rally again
3. The tighter and lower-volume the bar, the better

> *"From periods of price contraction come price expansion."*

#### Entry

- **Buy stop limit order** through the HIGH of the trigger bar
- Enter the next session (or intraday if ORB develops from the trigger bar)

#### Stop Loss

- Below the LOW of the trigger bar
- OR below the relevant key daily MA (10/21/50-day)
- Stop should be ≤ 1/3 of 20-day ADR%

#### Exit / Trade Management

Scale out approach:
- **First close below 10-day EMA** = exit signal (if stock likes the 10-day)
- **First close below 21-day EMA** = exit signal (if stock likes the 21-day)
- When stock gets **extended from 10-day EMA** (study the stock's character for the %)
  - APLD example: avg ~30% extension → then go "low of the day" for stop
  - When stock hits that % extended, switch to trailing low-of-day stops
- Partial exits at 1R, 2R, 3R (see Risk Management section)

#### Nuances

- **Closing below 10/21-day EMA** = often a trap by algos. Pay close attention to the NEXT bar — if it reverses strongly, it's a fake-out. Consider putting stop below the LOW of the bar that closed below (not above it)
- **Two back-to-back inside bars** = even higher quality trigger bar setup
- **Gap down reverse bar before trigger bar** = stronger setup (algos washed stops, then demand returned)
- When LEADING stocks all form trigger bars on the same day = very constructive for next session

---

### C. Opening Range Breakout (ORB) — 5-Minute Chart

The ORB is a **day trading / potential swing trade** setup based on the first 5-minute candle of the session.

#### A+ ORB Identification

The opening 5-minute candlestick must show:
1. **Opens near the LOW of the bar**
2. **Closes near the HIGH of the bar** (full green body)
3. **Relative strength vs. SPY and peers** — stock's first candle is bullish while SPY's is bearish or neutral
4. **Group theme confirmation** — other stocks in the same group/theme also lighting up green on ORB indicator
5. Stock is near key daily MAs on the daily chart (proximity to 10/21/50-day = adds quality)
6. Stock has been showing relative strength on the daily chart in the sessions PRIOR

> Jack's OB indicator settings: **ARVal 385, 20-day lookback, Narrow 10 ARVal, Tier 1 threshold 0.25, Tier 2 threshold 0.15**

#### ORB Quality Grading

- **A+**: Strong bullish 5-min candle (open=low, close=high) + RS vs. peers + RS vs. index + group confirmation
- **A**: Strong candle + RS vs. index (no group confirmation)
- **B/C**: Mixed or weak opening candle, even if stock has good ADR; OR when a peer is showing A+ while this one is only OK → downgrade to C

> INTC vs MU example: INTC opened at low, closed at high → A+. MU opened mixed → C/B. Pick INTC.  
> *"There is no point in going for MU on a 5-minute ORB when INTC, which likes to ORB as well, is so much stronger."*

#### Entry

- **Buy stop limit** through the HIGH of the first 5-minute candle
- OR through a subsequent high-of-day break if the stock holds the 5-min 6 EMA

#### Stop Loss

- Below the LOW of the first 5-minute candle
- Target: stop ≈ **1/3 of 20-day ADR%** ratio
  - INTC example: 1.3% stop vs 4.3% ADR = ~1/3 ratio → "really favorable"
  - If the ratio is >1/2 the ADR, the R:R gets out of whack → don't take it

#### Intraday Management (5-min 6 EMA Rule)

Hold above the 5-min 6 EMA:
- **Single close below 5-min 6 EMA**: NOT an exit — wait for back-to-back
- **Back-to-back closes below 5-min 6 EMA**: EXIT — this is the primary exit trigger
- Exception: If MACD is bearish AND price closes below → can exit on single close
- Key: After ORB, the best stocks NEVER have back-to-back closes below the 5-min 6 EMA all session

#### When to Hold for Swing

Hold for potential swing trade when:
- Stock never gets back-to-back closes below 5-min 6 EMA all session
- Stock makes new HIGH OF DAY when indexes are making new LOW OF DAY
- Stock is very strong all session (intraday RS confirms all day)
- Stock has a big base on daily chart + is breaking out of it

#### When NOT to Hold (Take Profits Intraday)

- Stock has exceeded its 20-day ADR% from low to high (fuel used up)
- Supply shoot forms at or above the ADR% level
- MACD turns bearish on 5-min + back-to-back closes below 5-min 6 EMA
- Apple-type action: goes up, then rolls over completely — don't hold

> *"When a stock is as strong as Intel that session, that's one I want to hold for a swing."*

#### 20-Day ADR% as "Fuel Tank"

- **20-day ADR% = size of the fuel tank** (how far stock typically moves in a day, excluding gaps)
- **Measure**: From intraday LOW to intraday HIGH (NOT including the opening gap)
- **1× ADR used**: Stock still has gas; continue riding
- **≥1× ADR**: Start watching for exhaustion; supply shoot = warning
- **>1.5× ADR**: Fuel nearly exhausted; prepare to exit
- When stock closes below 5-min 6 EMA at or above ADR% move → game over for the day

---

### D. Shakeout Demand Tails (Swing Trade Setup)

A **shakeout demand tail** (also called a "shakeout to Martail" in transcripts) is a **bullish reversal bar** with a long lower wick that:
- Undercuts a key daily MA or recent price low
- Then recovers strongly above it
- Volume can be elevated (institutions buying stops triggered below the MA)

#### Key Characteristics

- Long lower wick / hammer type candle
- Forms around: 10-day EMA, 21-day EMA, 50-day SMA, or BASE LOWS
- Closing price ideally well above the wick
- Can appear as the FIRST bar of a trigger bar sequence

> Example: AMD 2024 — shakeout demand at 21-day EMA before trigger bar. Rocket Lab — shakeout demand right at recent support, algos triggered stops then reversed.

#### Entry
- Buy stop limit through the HIGH of the shakeout demand candle

#### Stop Loss
- Below the LOW of the shakeout demand wick

---

### E. Gap Down Reverse Bars (Swing Trade Setup)

A **gap down reverse bar** is when a stock:
- GAPS DOWN below a key daily MA (or recent support)
- Then REVERSES strongly and closes back above it (or near high of day)
- Volume is often elevated (institutions defending a level)

> *"One bar can change everything. Can change the whole complexion of a chart."*

#### Key Context

- Appears especially in commodity/sector ETFs at 50-day SMA level
- Appears in leading stocks during broader index corrections
- After seeing this, next session may have very high quality trigger bars

#### Entry
- Buy stop limit through the HIGH of the gap down reverse bar (next session or intraday)

---

## 3. Entry Rules

### General Entry Hierarchy

1. **Group/theme ETF** must show RS (avoid entries when group ETF is in downtrend with RS at 52-week lows)
2. **Daily chart**: Stock near key MA(s), in uptrend or breaking out of base
3. **Relative strength**: Stock must show RS vs. SPY and vs. peer group on the daily chart
4. **Intraday**: Look for RS on 5-minute chart before and AT the setup formation
5. **Setup formation**: ORB, IML, or Trigger Bar meeting all quality criteria

### Entry Order Types

- **Buy stop limit order**: Placed above the high of the setup bar; activated when price breaks through
- Used for: Trigger bars, shakeout demands, gap down reverse bars (daily chart setups)
- Also used for ORB and IML when trading the 5-minute chart

### Entry Quality Filters

| Filter | Rule |
|--------|------|
| Initial stop as % of ADR | Stop must be ≤ 1/3 of 20-day ADR% |
| Intraday RS at entry | Stock should be near HIGH OF DAY, not low of day |
| Index timing | For IML: enter when index PAUSES its downtrend (not when actively flushing) |
| Volume at entry | Volume should be increasing on the breakout/reclaim candle |
| Group confirmation | For best entries: see other stocks in same group setting up simultaneously |

### The Asymmetric R:R Rule

> *"I fear not the man who has practiced 10,000 kicks once, but I fear the man who has practiced one kick 10,000 times."*

- Stop must be tight relative to potential move
- Target minimum 2:1 R:R from entry to first target
- Ideal R:R: 3:1 or better (stop is small fraction of ADR, potential move is multi-ADR%)
- Never take a trade where the stop is >50% of the 20-day ADR%

---

## 4. Stop Loss Rules

### Initial Stop Loss Placement

#### For Trigger Bars / Swing Entries
- Below the LOW of the trigger bar (or shakeout demand, gap down reverse bar)
- Below the relevant key daily MA if that provides a more logical level
- Typical range: 2–4% for swing trades
- **Rule**: Stop ≤ 1/3 of 20-day ADR%

#### For ORBs (5-minute)
- Below the LOW of the first 5-minute candle
- Stop ≈ 1/3 of 20-day ADR%
- INTC example: 1.3% stop, 4.3% ADR → ideal

#### For IMLs (5-minute)
- Option 1 (tight): Below the LOW of the IML reclaim candle (~1.5%)
- Option 2 (wide): Below the LOW OF DAY (~3%)
- Rule: Stop ≤ 1/3 of 20-day ADR%

### Stop Progression (Active Risk Mitigation)

Once in profit, move stops:
1. At **1× initial risk**: Free-roll via partial sale (see Risk Management)
2. At **2× initial risk**: Move hard stop to break-even minimum
3. As stock trends: Use 5-min 6 EMA (intraday) or 10/21-day EMA (swing) as trailing stop
4. When stock gets EXTENDED from 10-day EMA: Switch to "low of the day" trailing stop

### Key Stop Rules

- **Never move stop WIDER** once placed (discipline)
- **Leading stock close below 10 or 21-day EMA**: This can be an algo trap; consider placing stop BELOW THE LOW OF THAT BAR instead of above the close
- **Back-to-back closes below 5-min 6 EMA**: Hard exit for day trades / ORBs / IMLs
- **First close below 10-day EMA** (swing): Exit signal if stock was in 10-day EMA staircase
- **First close below 21-day EMA** (swing): Exit signal if using 21-day EMA as guide

---

## 5. Exit / Take Profit Rules

### Partial Exit (Free Rolling) Levels

Use the FIB tool in TradingView (set 0=stop, 1=entry, 2=1R, 3=2R, 4=3R):

| Level | Action | Math Example (entry $100, stop $98 = $2 risk, 12 shares) |
|-------|--------|----------------------------------------------------------|
| **1R (+2%)** | Sell **HALF** (6 shares) | Lock in $12 profit; offsets remaining $12 risk → free roll |
| **2R (+4%)** | Sell **THIRD** (4 shares) | Lock in $16 profit; offsets remaining $16 risk → free roll |
| **3R (+6%)** | Sell **QUARTER** (3 shares) | Lock in $18 profit; offsets remaining $18 risk → free roll |

> *"I find it difficult — more accurately, extremely frustrating — if I have a gain of two times my initial risk, then get stopped out at a loss."*

### Swing Trade Exit Rules (Position Sizing Around Multiple Exits)

- **Take partial off** when stock forms supply shoot intraday while near ADR% level
- **Take third off** at back-to-back 5-min 6 EMA close (intraday) while keeping swing portion
- **Exit remaining** on:
  - First close below 10-day EMA (staircase trades)
  - First close below 21-day EMA (if that's the relevant MA)
  - Stock goes 30–35% above 10-day EMA (extended) → switch to low-of-day stops
  - Supply shoot + exceeded 20-day ADR% intraday

### Optimizing Exit Timing by Stock Character

> Study EACH stock:
> 1. What % above its 10-day EMA does the stock typically get before reversing? (ADR extension study)
> 2. On big days, how far does it move? Compare to 20-day ADR%
> 3. What's been the most efficient exit MA historically for that stock?

- APLD: avg ~30% above 10-day EMA before reversal → switch to low-of-day at ~30%
- FLNC: big days average 13–14% from low → when it hits ~12% intraday, prepare to exit

### Intraday Exit Summary

| Signal | Action |
|--------|--------|
| Stock exceeds 20-day ADR% | Start watching for supply shoot/exhaustion |
| Supply shoot (long upper wick) at ADR% level | Tighten stop, partial exit |
| Back-to-back 5-min 6 EMA closes below | Exit remaining position |
| MACD bearish 5-min + below 5-min 6 EMA | Exit |
| Stock reverting to below 5-min 6 EMA + index rallying | Exit (IML exhausted) |

---

## 6. Risk Management Rules

### Position Sizing

- **Total risk per trade** = (position size × stop distance in $)
- Must be defined BEFORE entry
- Typical swing stop: 2–4% of stock price
- Size down in choppy markets; size up in strong trending markets
- **"Consistency in sizing"** = Jack's #1 goal for 2026: same process every time

### Account Risk Management

- Losses work **geometrically against you**:
  - -5% loss requires +5.26% to recover
  - -10% requires +11%
  - -50% requires +100%
  - -90% requires +900%
- Conclusion: **Never have large losses.** Tight stops are everything.
- Protect capital above all else; defense before offense

> *Sun Tzu: "Invincibility lies in the defense; the possibility of victory in attack."*

### Free Rolling (Most Important Risk Mitigation)

- **Always** free-roll trades by taking partial profit at 1R, 2R, or 3R
- In choppy markets: prioritize free-rolling at 1R (sell half at 2% gain if stop is 2%)
- This eliminates the emotional spiral of:  
  gain → loss → revenge trade → bigger loss → deeper hole

### Max Loss Per Day

Not explicitly stated in transcripts, but implied:
- Jack tracks daily PnL (shows 7-day streak of consistent green)
- Reduces size on choppy days ("ease off the gas pedal")
- Never revenge trades after stops

---

## 7. Market Conditions (When NOT to Trade)

### Index / Market Environment Assessment

Jack uses **phase 2 uptrend** as the primary operating condition.

**Trade aggressively:**
- Indexes in phase 2 uptrend, pulling back constructively to 21-day EMA
- Group ETFs showing 52-week highs on RS line
- Multiple leading stocks forming trigger bars / ORBs simultaneously
- "Trigger bars galore heading into the session" = very constructive

**Trade conservatively (reduce size):**
- Indexes in choppy, volatile market (Jack's description: "this is a really choppy market, I can't explain to you how choppy it is")
- Big V-shapes and TP-tent patterns (algos reversing intraday frequently)
- Stocks gap up through setups before entry possible
- Market characterized by "pop and drop" — stocks run up then reverse

**Do NOT trade (avoid setups):**
- Indexes in phase 4 downtrend
- Group ETF RS line at 52-week LOWS
- SPY down hard during IML/ORB setup with NO relative strength visible in your stock
- When the leading stocks you're watching are NOT showing intraday RS vs. the indexes
- When NO leading stocks have reversed yet during index downtrend (bad sign for IML timing)

### Index-Level Signals That Affect Setup Quality

- SPY making new LOW OF DAY at key time (9:40–9:50, 10:00–10:10, 10:25 ET) = potential IML forming
- SPY attempting HIGH OF DAY break then supply shoot = bad sign for index, good for leading stocks
- Triple Q's MACD negative + below 5-min 6 EMA = index is weak; look for IMLS in strong stocks
- Triple Q's and SPY BOTH recovering = IML may be exhausted; consider exit

### Key Intraday Times

- **9:30–9:40 ET**: ORB window — the first 5-minute candle defines the day
- **9:55–10:10 ET**: Common time for IMLs; indexes often reach a low around here
- **10:25 ET**: Notable reversal time (mentioned explicitly in transcript)
- **11:00 ET**: "Momentum leaders start turning around... pretty much exact same time the next session" — not accidental

---

## 8. Key Mistakes to Avoid

### Setup Selection Mistakes

1. **Trading the weaker stock when a stronger one is available in the same group**  
   → Jack's mistake: chose MU over INTC for ORB. INTC was far stronger (A+ vs C).  
   → Rule: When two stocks in the same group are setting up, always take the STRONGER one.

2. **Taking a setup without checking intraday RS vs. the major index**  
   → Always check: is the stock showing RS vs. SPY AND vs. its peer group?

3. **Entering a trigger bar without volume confirmation**  
   → Volume must be drying up (low volume = no sellers left). High volume pullback bar ≠ trigger bar.

4. **Triggering long when LEADING stocks are NOT showing RS**  
   → If the indexes are making a new low and NO leading stocks have reversed yet → do not enter IML

5. **Chasing stocks after they've already run >1× ADR% for the day**  
   → When fuel tank is empty, don't be a buyer up there

### Trade Management Mistakes

6. **Not free-rolling the position at 1R or 2R**  
   → Leads to emotional spiral: gain → full stop → revenge trade

7. **Exiting too early because you're scared (before back-to-back 5-min 6 EMA close)**  
   → Many leading ORBs and IMLs have ONE close below the 5-min 6 EMA that then recovers. Don't exit on single closes.

8. **Holding too long after back-to-back 5-min 6 EMA closes below + ADR% exceeded**  
   → Game is over; fuel is used. Don't hold hoping for more.

9. **Moving stop WIDER** when the trade is struggling  
   → Losses work geometrically against you.

10. **Not studying each stock's character before trading it**  
    → Every stock has preferred MAs, preferred extension %, preferred setup types. Ignoring this = worse timing.

### Market Context Mistakes

11. **Treating all market environments the same**  
    → Choppy markets require smaller size, faster free-rolling, more intraday management  
    → Trending markets allow holding for bigger moves

12. **Knowing too much fundamentally (over-analysis paralysis)**  
    → *"There is a point where you can know too much and it just messes with seeing the charts clearly for what they are telling you."*

13. **Exiting good positions because the INDEX is weak**  
    → If your stock is showing INTRADAY RS vs. the index, that IS the trade. Hold it.

14. **Picking stocks where the GROUP ETF RS line is at 52-week lows**  
    → No matter how good the individual stock looks, if the group is weak → skip it.

15. **Ignoring group theme confirmation**  
    → When only ONE stock in a group is showing ORB strength and the others are flat → lower conviction

---

## 9. What the Trading Bot Should Implement

Based on all transcripts, here are the specific criteria the bot likely lacks:

### A. Stock Screening / Universe Filters

- [ ] **20-day ADR% calculation** (excluding gaps): Must compute from intraday low to high averaged over 20 days
  - Momentum leader threshold: ADR% ≥ 3% (minimum), prefer ≥ 4%
  - TML range: 2.5–5% ADR%
- [ ] **50-day dollar volume** filter: ≥ $50M minimum, prefer ≥ $100M
- [ ] **Short interest** tracker: flag stocks with >20% of float short (potential short squeeze fuel)
- [ ] **RS Line**: Compute stock RS vs. SPY; track if making new 52-week highs on RS
- [ ] **Group/theme ETF RS line**: Track GDX, XOP, TAN, etc.; filter out groups where ETF RS is at 52-week lows
- [ ] **52-week RS high in base**: If RS line makes new 52-week high while stock is still in its base → very high priority

### B. Daily Chart Setup Detection

- [ ] **Trigger bar detector**:
  - Inside bar (high ≤ prev high AND low ≥ prev low)
  - Volume BELOW 20-day average volume (the lower the better)
  - Bar within ±2% of key daily MA (10 EMA, 21 EMA, 50 SMA)
  - Close in upper 30% of the bar's range (strong close = better)
- [ ] **Shakeout demand tail detector**:
  - Lower wick ≥ 1.5× body length
  - Bar touches or undercuts 10/21/50-day MA then recovers above it
- [ ] **Gap down reverse bar detector**:
  - Opens below prior day's low
  - Closes above prior day's low (or above key MA)
  - Close in upper 25% of the day's range
- [ ] **Key daily MA clustering detection**:
  - 10 EMA + 21 EMA + 50 SMA all within 3% of each other = high priority setup area
- [ ] **Ascending triangle / higher lows** in base detection
- [ ] **Phase detection**: Determine if stock is in Phase 2 uptrend or Phase 1 base

### C. Intraday Setup Detection

- [ ] **ORB quality scoring**:
  - First 5-minute candle: bullish if open in bottom 20% of range AND close in top 20% of range
  - Compare to SPY's first candle: if stock's candle is far stronger → A+
  - Compare to peer group: if multiple peers also strong → group confirmation
- [ ] **IML detector** (5-minute chart):
  - Stock reclaims 5-min 6 EMA (EMA-6 on 5-min chart)
  - MACD (6, 20, 9) crossing bullish on 5-min chart
  - Stock near HIGH OF DAY at moment of reclaim
  - SPY/QQQ near LOW OF DAY at moment of reclaim (inverse action)
- [ ] **5-min 6 EMA tracking**: Monitor if stock closes below 5-min 6 EMA; count consecutive closes below for exit signal
- [ ] **20-day ADR% fuel gauge**: Real-time calculation of (current intraday range from low to high, excl. gap) / (20-day ADR%)

### D. Relative Strength Calculations (Critical)

- [ ] **Intraday RS vs. SPY**: Does stock price move UP while SPY moves DOWN on same 5-min bars?
- [ ] **Intraday RS vs. peer group**: Compare stock vs. 3–5 peer stocks on same 5-min timeframe
- [ ] **RS before IML**: In 15 minutes before IML forms, is stock trend UP while QQQ trend DOWN?
- [ ] **High-of-day proximity**: Stock near HIGH OF DAY while index near LOW OF DAY = strong signal

### E. Entry Logic

- [ ] **Buy stop limit orders**: Place orders above the high of trigger bar / IML candle / ORB candle
- [ ] **Initial stop validation**: Check that (stop distance ÷ 20-day ADR%) ≤ 1/3 before accepting a trade
- [ ] **Group confirmation gate**: Only take ORB/IML if at least 1–2 other stocks in same group are also showing RS

### F. Risk Management / Position Sizing

- [ ] **Free-roll partial exits**:
  - Auto-sell HALF at 1× initial risk gained
  - Auto-sell THIRD at 2× initial risk
  - Auto-sell QUARTER at 3× initial risk
- [ ] **FIB levels**: Auto-calculate and display 1R, 2R, 3R from entry/stop
- [ ] **ADR-based position sizing**: Position size = (account risk $) / (stop distance $)
- [ ] **Stop never wider than 1/3 ADR%**: Hard rule

### G. Exit Logic

- [ ] **Back-to-back 5-min 6 EMA rule**: Exit full position on back-to-back closes below 5-min 6 EMA
- [ ] **ADR% fuel gauge exit**: When intraday move ≥ 1× ADR% AND supply shoot forms → tighten/exit
- [ ] **Supply shoot detector**: Long upper wick ≥ 1.5× body on 5-min chart = warning signal
- [ ] **Swing trade exits**: First close below 10-day EMA or 21-day EMA depending on stock character
- [ ] **Extension-based exit**: When stock is X% above its 10-day EMA (calculate X per stock from history) → switch to low-of-day trailing stop

### H. Market Condition Filters

- [ ] **Index phase detection**: Only trade aggressively if SPY/QQQ are in Phase 2 uptrend
- [ ] **Group ETF health check**: Daily scan — flag groups where RS line is at/near 52-week lows as NO-TRADE zones
- [ ] **"No RS leading stocks" gate**: Before taking IML, check if ANY leading momentum stocks have already shown RS vs. the index. If none have reversed → skip
- [ ] **Choppy market detection**: If recent sessions show multiple V-reversal intraday patterns → reduce size, target free-roll at 1R only

### I. Stock Character Database

- [ ] **Per-stock MA preference**: Track which MA each stock bounces from historically (10 EMA, 21 EMA, 50 SMA)
- [ ] **Extension % database**: Track how far each stock extends from 10-day EMA before reversing (use last 6–12 months of data)
- [ ] **Big day size**: Track average size of "big days" per stock vs. its 20-day ADR% (e.g. FLNC avg big day = 1.3× ADR)
- [ ] **Setup preference**: Track whether stock likes ORBs, IMLs, or trigger bars (based on historical success rate)

---

## 10. Key Indicators & Moving Averages

| Indicator | Settings | Usage |
|-----------|----------|-------|
| **5-min 6 EMA** | EMA, period 6, on 5-min chart | Primary intraday trend indicator; guide rail for ORBs and IMLs |
| **5-min 21 EMA** | EMA, period 21, on 5-min chart | Secondary intraday MA; sometimes used for stop trailing |
| **10-day EMA** | EMA, period 10, daily chart | Key MA for trigger bars in fast-moving momentum leaders |
| **21-day EMA** | EMA, period 21, daily chart | Key MA for trigger bars in TMLs and most momentum stocks |
| **50-day SMA** | SMA, period 50, daily chart | Key MA for TMLs; especially important in commodity/sector stocks |
| **65-day EMA** | EMA, period 65, daily chart | Secondary MA; sometimes last support before bigger breakdown |
| **200-day SMA** | SMA, period 200, daily chart | Major trend indicator; setups below 200-day = reduced quality |
| **MACD** | Custom: 6, 20, 9 (not standard 12,26,9) | Confirmation for IML; MACD turning positive = IML signal |
| **20-day ADR%** | Custom (from price data) | "Fuel tank" for intraday trades; initial stop sizing benchmark |
| **RS Line** | Stock price / SPY price ratio | Relative strength indicator; look for 52-week highs on RS line |
| **OB Indicator** | ARVal 385, 20-day, Narrow 10, T1=0.25, T2=0.15 | Jack's custom ORB quality highlighter |

---

## 11. The Four Phases of the Price Cycle (Core Framework)

All setups are contextualized within this:

| Phase | Description | Action |
|-------|-------------|--------|
| **Phase 1** | Accumulation base; price flat; volume drying up; institutions quietly buying | Look for base completion; trigger bars forming |
| **Phase 2** | Uptrend; staircase pattern; stock bounces off 10/21/50 MAs | **PRIMARY TRADING ZONE** — all setups active |
| **Phase 3** | Distribution top; supply shoots on volume; stock topping | Exit positions; watch for reversal |
| **Phase 4** | Downtrend; lower lows, lower highs | **NO LONG TRADES** |

> The four trade components map to: **Identify → Control → Mitigate → Optimize**  
> Always know which phase you're in before taking any setup.

---

## 12. Quick-Reference Checklist (Pre-Trade)

### Before entering any setup:

**Daily Chart:**
- [ ] Stock is Tier 1 (TML) or Tier 2 (Momentum Leader) or Tier 3 (Group Leader)
- [ ] ADR% ≥ 3% (Momentum Leader) or 2.5–5% (TML)
- [ ] 50-day dollar volume ≥ $50–100M
- [ ] Stock is in Phase 2 uptrend (or breaking out of Phase 1 base)
- [ ] Near key daily MA: 10 EMA / 21 EMA / 50 SMA
- [ ] RS line making 52-week highs or strongly trending up
- [ ] Group ETF is in uptrend with RS at 52-week highs (NOT lows)

**Setup Specifics:**
- [ ] Trigger bar: Volume drying up? Tight range? Inside day?
- [ ] ORB: First candle opens near low, closes near high? RS vs SPY?
- [ ] IML: 5-min 6 EMA reclaimed? MACD turning positive? Near high of day?

**Risk/Entry:**
- [ ] Initial stop ≤ 1/3 of 20-day ADR%?
- [ ] Entry is buy stop limit ABOVE high of setup candle
- [ ] Group theme confirmation present? (at least 1 other stock in group showing same RS)
- [ ] Free-roll plan: defined exit at 1R, 2R, 3R?
- [ ] Know which phase stock is in and which MA to use as trailing stop?

---

## 13. Key Verbatim Quotes (Strategy Rules in Jack's Own Words)

These are direct quotes from the transcripts — use these as the ground truth for bot rules:

| Quote | Source | Implication |
|-------|--------|-------------|
| *"Generally speaking, trigger bars are low volume inside days that appear around one or more key daily moving averages."* | Trigger Bar video | Exact trigger bar definition |
| *"They don't always have to be inside days, but generally speaking, looking for inside day or a very tight range bar."* | Trigger Bar video | Inside bar not strictly required |
| *"From periods of price contraction come price expansion."* | Trigger Bar + 2026 Setups | Core principle; tightness → move |
| *"The 5-minute 6 EMA is my favorite moving average intraday to ride these five-minute opening range breakouts."* | ORB video | Primary intraday MA |
| *"I see no correlation between really high volume and successful ORB."* | ORB video | Volume spike ≠ better ORB |
| *"When they start lighting up green on the OB indicator, in the vast majority of cases, it's going to be A or A+."* | ORB video | OB indicator = quality filter |
| *"Back-to-back closes below the 5-minute 6 EMA"* | ORB + IML videos | PRIMARY exit trigger |
| *"Relative strength precedes absolute strength."* | 2026 Setups video | RS on daily BEFORE big move |
| *"The biggest determining factor about whether a stock can go up... is the degree to which you see intraday relative strength specifically around a setup."* | 2026 Setups | RS is the #1 filter |
| *"When you have a leading stock around key daily moving averages and they are clustering... you want to pay attention to that."* | 2026 Setups | 10/21/50 clustering = high priority |
| *"The stock says hold me. I'm really, really strong. There's no need to sell me."* | Best Breakouts | Don't exit strong stock above 5-min 6 EMA |
| *"It is earnings and expectations of future earnings that really propel a share price higher."* | Blueprint 2 | TML selection criteria |
| *"Invincibility lies in the defense; the possibility of victory in attack."* | Risk Mgmt (Sun Tzu) | Risk management > profit seeking |
| *"The money doesn't disappear. The money moves."* | Blueprint 3 | Follow relative strength rotations |
| *"One bar can change everything. Can change the whole complexion of a chart."* | Blueprint 3 | Shakeout demand / gap down reverse bars |
| *"About 80% of trading volume in US stocks is algorithmic."* | INMERELO video | Context for why patterns repeat |
| *"There's no point going for MU on a 5-minute ORB when INTC, which likes to ORB as well, is so much stronger."* | ORB video | Always pick the strongest stock |

---

## 14. Specific Examples Referenced Across Videos

| Stock | Setup | Key Detail |
|-------|-------|------------|
| **Rocket Lab** | Trigger bars (4 examples) | ADR 7.81%; forms trigger bars near 10-day EMA repeatedly; staircase uptrend |
| **Tesla** | Trigger bars (3 examples) | Clear staircase; inside bars near 10-day EMA with low volume |
| **APLD** | Trigger bars | 29 Sep trigger bar; ~30% avg extension from 10-day EMA before reversal |
| **INTC** | A+ ORB (Dec 2, 2025) | 1.3% ORB stop vs 4.3% ADR (~1/3 ratio); opens near low, closes near high |
| **MU (Micron)** | C/B ORB vs. INTC | Same day as INTC; weaker opening candle; Jack's self-described mistake of taking MU over INTC |
| **FLNC** | A+ ORB (Jan 2, 2026) | Near 10/21/50 daily MA cluster; daily dogee while SPY sells off hard → RS signal; big move followed |
| **ONDS** | IML (Jan 2, 2026) | Stop option 1: ~1.5% (IML low); Option 2: ~3% (low of day); MACD 6,20,9 positive; moved ~12% |
| **Kim Ross Gold** | A+ ORB (Oct 15, 2025) | Went up 6.73% vs ADR 3.42% = 2× ADR; rode 5-min 6 EMA all day; inverse correlation with SPY |
| **Barrick Gold + Kinross** | Group ORB confirmation | All precious metal miners lit up green simultaneously → high conviction trade day |
| **OKA + SMR (Jun 11, 2024)** | Group ORB + IML | OKA +30% (~2.5× ADR), SMR +19% (~2× ADR) same day; all showed group theme confirmation |
| **GDX** | Group ETF RS analysis | RS at 52-week lows = no interest; RS turning up from base = look for leaders inside the group |
| **TAN (Solar ETF)** | Group ETF RS analysis | 52-week highs on RS while still in base = extremely strong area; vs. XOP (weak RS) |
| **NIO** | TML example (2020–2021) | EPS accelerated → stock went from $5 to $50+; topped when EPS growth started slowing |
| **Zoom** | TML example (2020–2021) | Topped while EPS still at peak (but rate of change slowing); market topped months before EPS turned negative |
| **Nvidia** | TML example | Started rally when EPS were down 51% YoY; market discounting future EPS acceleration; $100 → $1000 |
| **Hood (Robinhood)** | IML example | ADR ~5.57%; went up in face of index weakness at 11:05 ET (Nov 18, 2025); double bottom intraday → IML |

---

## 15. IML Indicator Configuration (Exact Settings)

From the INMERELO video:
- **Chart timeframe**: 5-minute
- **EMA for IML**: 5-minute 6 EMA (configurable but 6 is Jack's preferred)
- **MACD settings**: 6, 20, 9 (NOT standard 12, 26, 9 — "I want it to turn faster")
- **Candlestick filters**: Configurable bullish candle parameters (Jack has specific settings that capture the majority of valid bullish IML candles while filtering weaker ones)
- **Indicator name**: "IML EMA Reclaim Highlighter" (launched Nov 14, 2025)
- **Purpose**: Highlights candles where 5-min 6 EMA reclaim + MACD positive align
- **Related**: "US Opening 5-minute Candle Highlighter" for ORBs (separate indicator)

---

## 16. Intraday Double Bottom + IML Pattern

From INMERELO video (specific pattern worth bot detecting):

The cleanest IMLs often form with this exact intraday structure:
1. Index (QQQ) comes down → sets first intraday LOW
2. Index bounces briefly → then has "supply shoots" (back-to-back upper wicks) on 5-min chart
3. Index comes back down → **undercuts the prior low** (shakeout of stops)
4. Then **recovers sharply** — the IML candle forms (opens near low, closes near high)
5. MACD turns positive on this candle
6. Then: **go go go** — the best ones don't look back

> *"So you actually have a double bottom pattern developing intraday, and then the signal is right there — opens on the low of that 5-minute candlestick essentially, closes on the high of that 5-minute candlestick."*

This is distinguishable from weak IMLs where:
- The stock has supply shoots before the reclaim (weakens the entry)
- The reclaim candle is not a full-bodied bullish bar
- Other leading stocks have NOT yet turned around

---

*Last updated: February 2026 by Bob (AI assistant)*  
*Source: Jack Corsellis YouTube transcripts — 9 videos, ~4–5 hours of content*  
*Transcripts saved at: /tmp/jc_transcripts/*
