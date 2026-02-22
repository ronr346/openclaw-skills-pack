# Jack Corsellis — Breakout Trading Strategy Summary

**Source:** [jackcorsellis.com](https://jackcorsellis.com) + YouTube @JackCorsellis
**Style:** Breakout / Momentum trading (evolution of O'Neil, Livermore, Wyckoff, Qullamaggie)
**Market:** US Stocks
**Tools:** MarketSurge (IBD), TradingView, Interactive Brokers

---

## Core Philosophy

Jack Corsellis teaches breakout momentum trading based on studying the methods of legendary traders:
- **Jesse Livermore** — Trend following, leading stocks
- **Richard Wyckoff** — Supply/demand, accumulation/distribution
- **William O'Neil** — CANSLIM, cup-with-handle, relative strength
- **Kristjan Kullamägi (Qullamaggie)** — Episodic pivots, breakouts, momentum

He adapts these methods with his own observations from 10+ years of trading.

---

## The 5 Main Setups

### 1. Trigger Bars (PRIMARY SETUP)
**What:** A bar with low volume (volume dries up) after a basing/consolidation pattern. Entry is when price breaks above the trigger bar high.

**Rules:**
- Identify a stock in a base/consolidation
- Look for a bar where **volume dries up** (contraction)
- This is the "trigger bar"
- **Entry:** Buy stop limit above the trigger bar high
- **Stop loss:** 1 cent below the trigger bar low
- **Limit distance:** 0.25% to 1% above trigger bar high (balances fill probability vs risk)

**Example (Meta):**
- Trigger bar high: $511.28
- Stop loss: $506.01 (1¢ below trigger bar low)
- Buy stop at $511.28, limit at $513.86 (0.5% above)
- Initial risk: 1.03% to 1.53% depending on fill

### 2. Opening Range Breakout (ORB)
**What:** 5-minute opening range breakout — a day/swing trading setup.

**Rules:**
- Wait for the first 5 minutes of market open
- Mark the high and low of that 5-min candle
- **Entry:** Break above the 5-min high
- **Stop loss:** Below the 5-min low
- More active, "prove it to me" style entry
- Requires screen time during market open

**When to use:**
- When you want real-time confirmation
- When the stock has a catalyst (earnings, news)
- When you want tighter risk vs pre-planned orders

### 3. Shakeout Demand Tails
**What:** A sharp down move (shakeout) that reverses with a long tail/wick, showing demand.

**Rules:**
- Stock drops sharply on high volume (stops get triggered)
- Reverses intraday, forming a long lower tail
- Entry on reversal above the shakeout bar's high
- Stop below the tail low

### 4. Gap Down Reversals
**What:** Stock gaps down (bad news, selling) but reverses and closes positive.

**Rules:**
- Stock gaps down significantly
- During the day, it reverses and starts trending up
- Entry when it reclaims key levels
- Shows hidden demand / institutional buying

### 5. Intraday Mean Reversion Long
**What:** Stock pulls back to support (moving average, VWAP) during an uptrend and bounces.

**Rules:**
- Stock is in a strong uptrend
- Pulls back to key support (20MA, VWAP)
- Entry on reversal signal at support
- Tighter stops (below support level)

---

## Entry Methods (Detailed)

### Method A: Buy Stop Limit Orders (Pre-Planned)
- Plan the night before
- Set trigger price + max fill price + stop loss
- Broker executes automatically
- **Best for:** People who can't watch screens all day, want rules-based execution
- **Pros:** Pre-defined risk, no chasing, plan ahead
- **Cons:** Might miss fills on fast moves (especially thin stocks)

**"Knob" to turn:**
- Tighter limit (0.25-0.5% above trigger) = smaller stop, lower fill rate
- Wider limit (up to 1%) = better fill rate, larger initial risk

### Method B: Opening Range Breakout (Active)
- Watch the open in real-time
- Wait for 5-min range to establish
- Enter on breakout of the range
- **Best for:** Active traders with screen time
- **Pros:** Real-time confirmation, can see volume and demand
- **Cons:** Requires attention, more reactive/emotional

---

## Key Concepts

### Relative Strength (RS) Line
- Jack built a custom **RS Line indicator** on TradingView
- Shows stock's performance vs S&P 500
- **Blue dot = new 52-week RS high** (bullish signal)
- Stock making new RS highs = outperforming the market
- Use this to filter: only trade stocks with strong RS

### Volume Analysis
- **Volume contraction** before breakout = good (less supply)
- **Volume expansion** on breakout = confirmation (demand)
- Compare volume to average (above-average on breakout days)
- Volume dry-up on trigger bars = key signal

### Risk Management
- Define max risk BEFORE entering (buy stop limit with stop loss)
- Compare initial risk % to stock's **20-day ADR%** (Average Daily Range)
- If risk > ADR%, the trade may not make sense
- **Free roll target:** Move stop to breakeven after stock moves in your favor
- Position sizing based on risk per trade (usually 1-2% of account)

### "Look Left" on the Chart
- Always check historical support/resistance levels
- Where did price stall before?
- Where is the next resistance?
- This determines profit targets and risk/reward

---

## How This Connects to Ron's Trading Bot

Ron's bot uses **breakout trading with volume analysis** via Interactive Brokers. Based on the code (Version 6.2):

**What the bot does:**
- Connects to IB via `ib_insync`
- Evaluates the LAST CLOSED bar (not first bar of day)
- Compares volume to same bar position in previous days
- Uses risk tiers (flat risk, no multiplier)
- Auto-syncs DB with actual positions

**Alignment with Jack's method:**
- ✅ Volume analysis (bot compares volume to historical)
- ✅ Interactive Brokers (same broker Jack uses)
- ✅ Risk management (risk tiers in bot)
- ✅ Breakout detection (bar analysis)

**Potential improvements based on Jack's methodology:**
1. **Add RS Line filtering** — Only trade stocks with RS > market
2. **Add trigger bar detection** — Look for volume contraction before breakout
3. **Add ADR% check** — Compare risk to stock's typical daily range
4. **Add Opening Range Breakout** — 5-min ORB as alternative entry
5. **Add shakeout detection** — Long tail reversal patterns

---

## Learning Path (From Jack's Content)

### Free (YouTube @JackCorsellis):
- "Trading STOCK BREAKOUTS is SUPER EASY" — Core breakout methodology
- "5-MINUTE OPENING RANGE BREAKOUT" — ORB setup detailed
- "Best Free BREAKOUT INDICATOR Ever" — RS Line and screening
- Stockopedia thread: "Optimal Breakout & Spring Charts To Study"

### Paid (jackcorsellis.com — $20 trial):
- **Blueprint Trading Course** (30 hours, 12 parts)
- Daily session plans (pre-market + post-session)
- 2x weekly live coaching calls (Zoom)
- Custom stock screener
- Community (not Discord — custom platform)

### Additional Resources:
- **TradingView:** Jack Corsellis RS Line indicator (free)
- **MarketSurge:** Stock screening (discounted via Jack's referral)
- **r/qullamaggie** — Reddit community for similar breakout traders

---

## Summary for Ron

Your trading bot is already built on solid foundations that align with Jack Corsellis's methodology. The main areas to level up:

1. **RS Line filtering** — Biggest edge. Only trade stocks outperforming the market.
2. **Trigger bar detection** — Volume contraction before breakout = highest probability entries.
3. **Multiple entry methods** — Add ORB alongside your current system.
4. **ADR% risk check** — Don't take trades where risk > stock's typical daily move.

After your exam, we can implement these improvements in your bot. 🚀
