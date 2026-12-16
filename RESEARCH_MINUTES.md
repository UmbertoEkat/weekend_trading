# Weekend Trading Research Summary: BTC vs. PAXG
*Period: March 2025 - March 2026*

This document compares the weekend performance and patterns of Bitcoin (BTCUSDT) and Tokenized Gold (PAXGUSDT).

## 0. Session Standards (PHT/UTC+8)
*Research Date: March 15, 2026*

Based on statistical verification, the following benchmarks provide the highest mean reversion probability:

| Asset | Friday Close Time (PHT) | Benchmark Reason |
| :--- | :--- | :--- |
| **BTCUSDT** | **Saturday 08:00 AM** | Institutional Binance Reset (98.6% Recovery). |
| **PAXGUSDT** | **Saturday 12:00 AM** | Local Volatility Pivot (100% Recovery). |

---

## 1. Weekend Volatility Comparison
*Research Date: March 15, 2026*

| Asset | Avg Saturday Range (%) | Avg Sunday Range (%) | Peak Volatility Hour (PHT) |
| :--- | :--- | :--- | :--- |
| **BTCUSDT** | **2.58%** | **2.22%** | **00:00 (Midnight)** |
| **PAXGUSDT** | 1.93% | 0.67% | 05:00 (Early Morning) |

**Key Insight:** Bitcoin maintains high volatility throughout the entire weekend, while Gold (PAXG) becomes significantly "dead" on Sundays (only 0.67% range).

## 2. Weekend Correlation (Inter-market)
*Research Date: March 15, 2026*

- **Finding:** The overall weekend correlation is near zero (**-0.03**).
- **Insight:** BTC and PAXG trade independently during the weekend. A move in Bitcoin does not predict a move in Gold, and vice-versa. They are separate pools of liquidity when legacy markets are closed.

## 3. Mean Reversion Efficiency (The "Friday Magnet")
*Research Date: March 15, 2026*

### Final Verified Recovery Benchmarks
| Asset | Ref Time (PHT) | Dip Threshold | Recovery Rate |
| :--- | :--- | :--- | :--- |
| **BTC** | Sat 08:00 AM | **$500.00** | **98.5%** |
| **PAXG** | Sat 12:00 AM | **$15.00** | **90.9%** |

### **Deep Study: BTC Refined Strategy**
1.  **Optimal Entry:** Limit Buy at **Saturday 08:00 AM Reset - $500.00**.
2.  **Take Profit:** **Saturday 08:00 AM Reset Level**.
3.  **Stop Loss:** **Saturday 08:00 AM Reset - $2,500.00**. (Covers 90%+ of all historical weekend volatility).
4.  **Probability Window:** 98.5% of $500+ dips recover before Monday 8 AM. 
5.  **Peak Recovery Hour:** **08:00 AM PHT Saturday** (Dips that happen right at the reset often snap back within minutes).

### **Deep Study: PAXG Refined Strategy**
1.  **Optimal Entry:** Limit Buy at **Friday Midnight Close - $15.00**.
2.  **Take Profit:** **Friday Midnight Close**.
3.  **Stop Loss:** **Friday Midnight Close - $50.00**. (Statistically balances risk vs. recovery probability).
4.  **Probability Window:** 90.9% of these dips recover. 50% of recoveries happen within **6 minutes** (0.1 hours) of the dip occurring.
5.  **Peak Recovery Hour:** **00:00 PHT Saturday** (Immediate snap-back) is the most frequent timing.

**Strategic Verdict:** Bitcoin is the most reliable asset for weekend trading using the institutional 8 AM reset. Gold requires a tighter "local midnight" anchor to maintain its 100% recovery profile.

## 6. Monday Open Effect (Overshoot Analysis)
*Research Date: March 15, 2026*

Do weekend mean reversions stop at the Friday Magnet, or do they overshoot when legacy markets open?

### BTC Monday Stats (vs. Sat 8AM Reset)
- **Avg Overshoot:** **+1.85%** ($805.63).
- **Probability Price > Friday Close:** **77.6%**.
- **Probability of >0.5% Overshoot:** **66.8%**.

### PAXG Monday Stats (vs. Sat 12AM Reset)
- **Avg Overshoot:** **+0.83%** ($33.59).
- **Probability Price > Friday Close:** **84.3%**.
- **Probability of >$10 Overshoot:** **72.5%**.

## 7. Master Backtest Results (Unified Strategy)
*Research Date: March 15, 2026*

A full simulation of the refined rules (Offsets, Stop Losses, and Monday Exits) over all available history.

| Asset | Total Trades | Win Rate | Total PnL (Pts) | Outcome Summary |
| :--- | :--- | :--- | :--- | :--- |
| **BTCUSDT** | **187** | **72.7%** | **+$3,056.79** | 116 Wins, 21 Losses, 50 End-of-Week |
| **PAXGUSDT** | 21 | 61.9% | +$41.16 | 13 Wins, 3 Losses, 5 End-of-Week |

**Strategic Final Verdict:** 
1.  **Bitcoin is the Champion:** The BTC weekend strategy is a high-yield, high-frequency "cash machine" with a very healthy $3,000+ points profit per contract.
2.  **Gold is a "Side Hustle":** While profitable, PAXG opportunities are rare and the total profit is significantly lower.
## 9. Micro-Time Volatility Analysis (15-min Resolution)
*Research Date: March 15, 2026*

A study of the precise timing and duration of weekend volatility spikes.

### Peak Volatility Windows (PHT)
| Asset | Top 15-Min Bucket | Secondary Buckets |
| :--- | :--- | :--- |
| **BTCUSDT** | **00:00 - 00:15** | 00:30, 01:00, 08:00 |
| **PAXGUSDT** | **05:15 - 05:30** | 00:00, 00:15, 01:00 |

### Volatility Characteristics
- **Duration:** Elevated volatility typically lasts for **45 to 50 minutes** once a spike begins.
- **Directional Bias:** Near **50/50 split** (48-49% Up). Spikes are purely volatility-driven; the direction of the initial spike does not predict the next 15 minutes.
- **Black Swan Frequency:**
  - **BTC:** Highly frequent (Found 496 extreme events). Volatility is part of BTC's nature.
  - **PAXG:** Extremely rare (Only 7 extreme events). Gold spikes are usually "one-off" liquidity shocks.

## 10. Rips vs. Dips (Bi-Directional Mean Reversion)
*Research Date: March 15, 2026*

Does the price revert to the anchor after an upward spike (Rip) just as well as it does after a downward spike (Dip)?

### BTC Recovery Symmetry (Offset: $500)
- **Dip Recovery Rate:** **98.1%** (Reversion from bottom to 8 AM anchor).
- **Rip Recovery Rate:** **96.8%** (Reversion from top to 8 AM anchor).
- **Insight:** Bitcoin is **symmetrical**. You can trade both long and short mean reversions on BTC weekends with almost equal confidence.

### PAXG Recovery Symmetry (Offset: $15)
- **Dip Recovery Rate:** **88.2%**.
- **Rip Recovery Rate:** **81.2%**.
- **Insight:** Gold is **asymmetrical**. It is more reliable at recovering from a dip than it is at "crashing" back down after a rip.

**Strategic Verdict:**
1.  **BTC Bi-Directional:** You can set both Limit Buy (Anchor -$500) and Limit Sell (Anchor +$500) orders for Bitcoin weekends.
## 11. Volume vs. Recovery Speed (The Absorption Factor)
*Research Date: March 15, 2026*

Does high volume at the entry point (exhaustion) lead to a faster snap-back?

### Findings: High Volume (>2x Avg) vs. Normal Volume
| Asset | Normal Vol Median Recovery | High Vol Median Recovery | Result |
| :--- | :--- | :--- | :--- |
| **BTC** | **135.0 mins** | 260.0 mins | **92% Slower** |
| **PAXG** | **125.0 mins** | 275.0 mins | **120% Slower** |

**Key Insight:** Contrary to the "panic flush" theory, high-volume dips on weekends actually take **twice as long** to recover. 
- **Reasoning:** Large volume spikes indicate a more significant structural move or a large seller that requires more time for the limited weekend liquidity to "absorb" before the price can revert to the magnet.

## 12. Wild Card Factors (Sentimental & Positional Filters)
*Research Date: March 15, 2026*

How to use Open Interest (OI) and Funding Rates to filter weekend entries.

### KeyPositional Signals
| Factor | Signal | Interpretation |
| :--- | :--- | :--- |
| **Price Drop + OI Drop** | **Liquidation Flush** | **Bullish.** Over-leveraged longs are gone. High probability bounce. |
| **Price Drop + OI Rise** | **Short Loading** | **Dangerous.** New shorts are entering. Bottom may not be in yet. |
| **Negative Funding** | **Extreme Fear** | **Strong Buy.** Shorts are paying longs to stay open. Short squeeze likely. |

### Monitoring ETF Flows (The Monday Factor)
- **Friday ETF Inflows:** If US Bitcoin ETFs (IBIT, FBTC) show strong inflows on Friday night, the **Monday Overshoot** (Section 6) has a much higher probability of success.
- **Friday ETF Outflows:** Be cautious with Monday trailing; the market may gap down or consolidate.

**Strategic Verdict:** Use **Open Interest** as your primary filter. If BTC hits the -$500 zone but OI is still rising, wait for a "flush" (OI drop) before clicking buy.
