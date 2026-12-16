"""
Download historical Funding Rates and Open Interest for BTCUSDT.
Used to correlate with weekend mean reversion success.
"""

import pandas as pd
import requests
import time
import pytz
from datetime import datetime

SYMBOL = "BTCUSDT"
PH_TIMEZONE = pytz.timezone("Asia/Manila")

def download_funding():
    print(f"Fetching funding rates for {SYMBOL}...")
    url = "https://fapi.binance.com/fapi/v1/fundingRate"
    params = {"symbol": SYMBOL, "limit": 1000}
    response = requests.get(url, params=params)
    data = response.json()
    
    df = pd.DataFrame(data)
    df['time'] = pd.to_datetime(df['fundingTime'], unit='ms', utc=True).dt.tz_convert(PH_TIMEZONE)
    df['fundingRate'] = pd.to_numeric(df['fundingRate'])
    df.to_csv("BTC_funding_history.csv", index=False)
    print("Funding data saved.")

def download_oi_hist():
    # Note: Binance historical OI endpoint is often limited or requires specific data API
    # We will try the global futures data API
    print(f"Fetching Open Interest history for {SYMBOL}...")
    url = "https://fapi.binance.com/futures/data/openInterestHist"
    params = {"symbol": SYMBOL, "period": "1h", "limit": 500} # Last 500 hours
    try:
        response = requests.get(url, params=params)
        data = response.json()
        df = pd.DataFrame(data)
        df['time'] = pd.to_datetime(df['timestamp'], unit='ms', utc=True).dt.tz_convert(PH_TIMEZONE)
        df['sumOpenInterest'] = pd.to_numeric(df['sumOpenInterest'])
        df.to_csv("BTC_oi_history.csv", index=False)
        print("OI data saved.")
    except Exception as e:
        print(f"Error fetching OI: {e}")

if __name__ == "__main__":
    download_funding()
    download_oi_hist()
