# GEMINI Mandates: Weekend Trading Research (BTC vs PAXG)

This document defines the research mandates for the `project_folders/weekend_trading` workspace.

## 0. Focus: Weekend Dynamics
- **BTCUSDT:** Crypto-native asset, trades 24/7 with primary weekend liquidity.
- **PAXGUSDT:** Gold-backed asset, trades 24/7 on Binance but follows physical gold market cycles.
- **Objective:** Compare how these two assets behave when traditional markets are closed (Saturday/Sunday).

## 1. Research Objectives
- Identify the "Weekend Correlation": Do BTC and PAXG move together when legacy markets are off?
- Quantify "Volatility Clusters": Which hours of the weekend are most explosive for both?
- Compare "Mean Reversion" success rates: Does BTC revert faster than PAXG on weekends?
- Develop a "Multi-Asset Weekend Signal" based on the relationship between the two.

## 2. Output Standards
- **Location:** All research outputs (CSV, HTML charts, summary reports) must be saved in this directory.
- **Timezone:** Always use **Philippine Time (UTC+8)** for all time-based analysis.

## 3. Data Assets
- **BTC Data:** `BTCUSDT_5m_updated.csv`
- **PAXG Data:** `PAXGUSDT_5m_updated.csv`

## 4. Coding & Validation
- Adhere to the root `GEMINI.md` standards (PEP 8, Type Hints, Google-style docstrings).
- Always include a side-by-side Plotly visualization for BTC vs PAXG weekend activity.
