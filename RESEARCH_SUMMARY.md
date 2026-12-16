# Master Weekend Trading Research Summary: BTC & PAXG
*Finalized: March 15, 2026 | Timezone: PHT (UTC+8)*

This document serves as the definitive guide for weekend mean-reversion trading for Bitcoin (BTCUSDT) and Tokenized Gold (PAXGUSDT).

---

## 1. Institutional Session Standards
To maintain high-probability "Magnets," the following session anchors must be used:

| Asset | Anchor Day/Time | Benchmark Reason |
| :--- | :--- | :--- |
| **BTCUSDT** | **Saturday 08:00 AM** | Institutional Binance Daily Reset. |
| **PAXGUSDT** | **Saturday 12:00 AM** | Local Volatility Pivot (superior to 5 AM NY Close). |

---

## 2. Optimized Entry & Recovery Benchmarks
Based on deep statistical study of the last 1-2 years of data.

| Asset | Entry Offset | Win Rate | Stop Loss | Recovery Profile |
| :--- | :--- | :--- | :--- | :--- |
| **BTC** | **+/- $500.00** | **98.5%** | **$2,500.00** | Symmetrical (Rips and Dips recover equally). |
| **PAXG** | **-$15.00** | **90.9%** | **$50.00** | Asymmetrical (Buy Dips; Fading Rips is risky). |

---

## 3. High-Resolution Timing (Micro-Volatility)
The "Golden Hours" for volatility expansion and snap-backs:

*   **BTC Prime Window:** **00:00 - 01:00 PHT Saturday**. (Midnight spikes).
*   **PAXG Prime Window:** **05:15 - 05:45 PHT Saturday**. (NY Close transition).
*   **Duration:** Volatility typically settles **45-50 minutes** after a spike begins.

---

## 4. The "Monday Effect" (Exit Optimization)
Both assets exhibit a high probability of overshooting the Friday Magnet on Monday morning.

*   **BTC Avg Overshoot:** **+1.85%** ($805.63).
*   **PAXG Avg Overshoot:** **+0.83%** ($33.59).
*   **Exit Protocol:** Take **70% Profit** at the Anchor Price. Trail the remaining **30%** with a break-even stop into Monday 12:00 PM PHT.

---

## 5. Positional Wild Cards (The Elite Filter)
Use these futures-specific signals to confirm high-conviction entries:

1.  **The Liquidation Flush:** If Price drops to -$500 AND **Open Interest (OI) drops**, the bounce is highly likely to be immediate.
2.  **The Short Trap:** If Price drops to -$500 AND **OI rises**, expect further chop; wait for an OI drop before entering.
3.  **Negative Funding:** If Funding Rate goes **negative**, increase position size for a "Short Squeeze" snap-back.

---

## 6. Volume & Speed (Absorption)
*   **Low Volume Dips:** Fast snap-back (Median: **~2 hours**).
*   **High Volume Dips (>2x Avg):** Slow absorption (Median: **~4.5 hours**).
*   **Verdict:** Do not panic if a high-volume trade takes hours to recover; it is structurally normal.

---

## 7. Master Strategy Protocol (Step-by-Step)
1.  **Friday Midnight:** Record the PAXG price. Set a Limit Buy at **-$15**.
2.  **Saturday 08:00 AM:** Record the BTC price. Set a Limit Buy at **-$500** and Limit Sell at **+$500**.
3.  **Saturday/Sunday:** Monitor the **Unified Weekend Monitor** script.
4.  **Entry Triggered:** Check **Open Interest**. If OI is dropping, it's a "Green Light" trade.
5.  **Recovery:** Close 70% at the Anchor price.
6.  **Monday:** Trail the final 30% until 12:00 PM PHT.
