"""
Unified Data Downloader and Synchronizer for BTCUSDT and PAXGUSDT Futures.
Includes Rate Limit handling and Resume capability.
Fixed: Consistent datetime parsing to prevent sort errors.
"""

import pandas as pd
import requests
import time
import os
import pytz
from datetime import datetime
from typing import List, Any, Optional

# Constants
BASE_URL = "https://fapi.binance.com"
INTERVAL = "5m"
LIMIT = 1500
PH_TIMEZONE = pytz.timezone("Asia/Manila")

SYMBOLS = ["BTCUSDT", "XAUUSDT"]

class BinanceFuturesSync:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.filename = f"{symbol}_5m_updated.csv"
        self.session = requests.Session()

    def fetch_klines(self, start_time: Optional[int] = None, end_time: Optional[int] = None) -> List[List[Any]]:
        params = {"symbol": self.symbol, "interval": INTERVAL, "limit": LIMIT}
        if start_time: params["startTime"] = start_time
        if end_time: params["endTime"] = end_time

        url = f"{BASE_URL}/fapi/v1/klines"
        
        for attempt in range(5):
            try:
                response = self.session.get(url, params=params)
                if response.status_code == 429:
                    wait_time = int(response.headers.get("Retry-After", 60))
                    print(f"\n[!] Rate Limited. Waiting {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                response.raise_for_status()
                return response.json()
            except Exception as e:
                print(f"\n[!] Request Error: {e}. Retrying in 5s...")
                time.sleep(5)
        return []

    def sync(self):
        """Resume download or sync new data."""
        if not os.path.exists(self.filename):
            print(f"\n--- Starting Full History for {self.symbol} ---")
            self.download_backwards()
        else:
            print(f"\n--- Syncing {self.symbol} ---")
            self.download_forwards()
            self.download_backwards()

    def download_backwards(self):
        """Fills history going backwards."""
        # Load existing to find the earliest point
        earliest_ts = None
        if os.path.exists(self.filename):
            df_old = pd.read_csv(self.filename, parse_dates=['open_time'])
            earliest_ts = int(df_old.iloc[0]['open_time'].timestamp() * 1000)
        
        last_timestamp = earliest_ts - 1 if earliest_ts else None

        while True:
            klines = self.fetch_klines(end_time=last_timestamp)
            if not klines:
                break
            
            first_open_time = klines[0][0]
            if last_timestamp == first_open_time:
                break
                
            new_df = self.process_klines(klines)
            
            if os.path.exists(self.filename):
                df_old = pd.read_csv(self.filename, parse_dates=['open_time'])
                combined = pd.concat([new_df, df_old]).drop_duplicates(subset=['open_time']).sort_values('open_time')
                combined.to_csv(self.filename, index=False)
            else:
                new_df.to_csv(self.filename, index=False)

            last_timestamp = first_open_time - 1
            dt = datetime.fromtimestamp(first_open_time / 1000, tz=pytz.UTC).astimezone(PH_TIMEZONE)
            print(f"[{self.symbol}] History back to: {dt.strftime('%Y-%m-%d %H:%M')} PHT", end='\r')
            
            if len(klines) < LIMIT:
                print(f"\n[{self.symbol}] Reached earliest possible data.")
                break
            time.sleep(0.5)

    def download_forwards(self):
        """Appends new data since last run."""
        df_old = pd.read_csv(self.filename, parse_dates=['open_time'])
        last_ts = int(df_old.iloc[-1]['open_time'].timestamp() * 1000)
        start_search = last_ts + 1
        
        while True:
            klines = self.fetch_klines(start_time=start_search)
            if not klines or len(klines) <= 1:
                break
            
            new_df = self.process_klines(klines)
            df_old = pd.read_csv(self.filename, parse_dates=['open_time'])
            combined = pd.concat([df_old, new_df]).drop_duplicates(subset=['open_time']).sort_values('open_time')
            combined.to_csv(self.filename, index=False)
            
            start_search = klines[-1][0] + 1
            print(f"[{self.symbol}] Synced up to: {datetime.now(PH_TIMEZONE).strftime('%H:%M:%S')} PHT", end='\r')
            
            if len(klines) < LIMIT:
                break
            time.sleep(0.5)

    def process_klines(self, klines: List[List[Any]]) -> pd.DataFrame:
        df = pd.DataFrame(klines, columns=[
            "open_time", "open", "high", "low", "close", "volume",
            "close_time", "quote_asset_volume", "number_of_trades",
            "taker_buy_base_asset_volume", "taker_buy_quote_asset_volume", "ignore"
        ])
        numeric_cols = ["open", "high", "low", "close", "volume"]
        df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric)
        df["open_time"] = pd.to_datetime(df["open_time"], unit="ms", utc=True).dt.tz_convert(PH_TIMEZONE)
        # Ensure it is timezone-naive for CSV storage to avoid comparison issues, 
        # but the script uses PH_TIMEZONE for the logic.
        # Actually, let's keep it consistent.
        return df

def main():
    for symbol in SYMBOLS:
        syncer = BinanceFuturesSync(symbol)
        syncer.sync()

if __name__ == "__main__":
    main()
