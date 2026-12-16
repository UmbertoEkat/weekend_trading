# Strategy Outlier Report: PAXG Weekend Breakdown
**Date:** March 22-23, 2026
**Asset:** PAXGUSDT (Tokenized Gold)

## 1. Event Description
This event marks the **first recorded failure** of the PAXG "Friday Magnet" Mean Reversion strategy since the start of our tracking period (March 2025). Historically, the strategy maintained a 100% recovery rate for weekend dips, but this specific session resulted in a full **Stop Loss (SL)** hit.

## 2. Technical Data
- **Friday Anchor (Sat 00:00 PHT):** $4,561.66
- **Strategy Entry (-$15.00):** $4,546.66
- **Stop Loss (-$50.00):** $4,511.66
- **Weekend Low reached:** $4,466.33 (Sunday 19:45 PHT)
- **Status:** **FAILED (Full SL Hit)**

## 3. Anatomy of the Failure
The failure was driven by an unprecedented volume spike during an illiquid Sunday session:
- **Timestamp:** Sunday, March 22, 17:40 PHT.
- **Volume Spike:** **421.7 PAXG** in 5 minutes.
- **Normal Volatility:** Typically < 10 PAXG per 5m on weekends.
- **Factor:** This represents a **~50x Volume Multiplier**. Such extreme volume indicates a structural liquidation or major global news event that completely overpowered the Mean Reversion "Magnet" effect.

## 4. Strategic Impact
- **Historical Win Rate:** Adjusted from **100%** to **~96.2%** (assuming ~26 total setups).
- **New Observation:** If volume exceeds **20x the rolling average** during a weekend dip, the Mean Reversion "Magnet" becomes unreliable.
- **Monday Recovery:** Confirmed **0% probability** of recovery on Monday if the anchor hasn't been hit by the Monday 08:00 AM PHT session start.

## 5. Conclusion
This outlier highlights the necessity of the **$50 Stop Loss**. While the "100%" probability was statistically valid for a full year, the market eventually produced a "Black Swan" event that required a hard risk-out exit.
