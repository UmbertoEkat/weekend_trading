"""
Unified Weekend Mean Reversion Monitor (BTC & PAXG) with Wildcard Filters.
Scans every 30 seconds for:
- BTC (Bi-Directional): Sat 08:00 AM Reset +/- $500
- PAXG (Long Only): Sat 12:00 AM Reset - $15
- Wildcards: Open Interest Trend & Funding Rates
"""

import pandas as pd
import requests
import pytz
import time
import os
from datetime import datetime, timedelta

# ANSI Color Codes
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Constants
PH_TIMEZONE = pytz.timezone("Asia/Manila")
API_URL = "https://fapi.binance.com/fapi/v1"

# Strategic Parameters
BTC_OFFSET = 500.0
PAXG_OFFSET = 15.0

def fetch_ref_price(symbol, hour, day_name='Saturday'):
    """Fetches the reference price for the weekend anchor."""
    params = {"symbol": symbol, "interval": "1h", "limit": 100}
    try:
        response = requests.get(f"{API_URL}/klines", params=params)
        data = response.json()
        df = pd.DataFrame(data)
        df['time'] = pd.to_datetime(df[0], unit="ms", utc=True).dt.tz_convert(PH_TIMEZONE)
        matches = df[(df['time'].dt.day_name() == day_name) & (df['time'].dt.hour == hour)]
        if not matches.empty:
            return pd.to_numeric(matches.iloc[0][1]) # Open price of anchor hour
    except:
        return None
    return None

def fetch_market_data(symbol):
    """Fetches price, OI, and Funding Rate in parallel."""
    try:
        # 1. Price
        p_resp = requests.get(f"{API_URL}/ticker/price", params={"symbol": symbol})
        price = float(p_resp.json()['price'])
        
        # 2. Open Interest
        oi_resp = requests.get(f"{API_URL}/openInterest", params={"symbol": symbol})
        oi = float(oi_resp.json()['openInterest'])
        
        # 3. Funding Rate (from Premium Index)
        f_resp = requests.get(f"{API_URL}/premiumIndex", params={"symbol": symbol})
        funding = float(f_resp.json()['lastFundingRate'])
        
        return price, oi, funding
    except:
        return None, None, None

def get_oi_change(symbol):
    """Fetches 1-hour change in Open Interest."""
    try:
        params = {"symbol": symbol, "period": "5m", "limit": 12} # Last 1 hour
        resp = requests.get("https://fapi.binance.com/futures/data/openInterestHist", params=params)
        data = resp.json()
        if data and len(data) >= 12:
            start_oi = float(data[0]['sumOpenInterest'])
            end_oi = float(data[-1]['sumOpenInterest'])
            return ((end_oi - start_oi) / start_oi) * 100
    except:
        return 0.0
    return 0.0

def monitor():
    os.system('cls' if os.name == 'nt' else 'clear')
    now = datetime.now(PH_TIMEZONE)
    
    print(f"{CYAN}{BOLD}--- UNIFIED WEEKEND MONITOR + WILDCARDS (PHT) ---{RESET}")
    print(f"Current Time: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 65)

    # 1. BTC Status
    btc_ref = fetch_ref_price("BTCUSDT", 8)
    if btc_ref:
        price, oi, funding = fetch_market_data("BTCUSDT")
        oi_chg = get_oi_change("BTCUSDT")
        
        btc_buy = btc_ref - BTC_OFFSET
        btc_sell = btc_ref + BTC_OFFSET
        
        print(f"{BOLD}BTCUSDT (Anchor: Sat 08:00 AM){RESET}")
        print(f"Anchor: ${btc_ref:,.2f} | Current: ${price:,.2f}")
        
        # Positional Info
        oi_color = RED if oi_chg > 0 else GREEN
        funding_color = RED if funding > 0.01 else (GREEN if funding < 0 else YELLOW)
        print(f"Open Interest: {oi:,.2f} ({oi_color}{oi_chg:+.2f}% 1h{RESET})")
        print(f"Funding Rate:  {funding_color}{funding:.4%}{RESET}")
        
        if price <= btc_buy:
            status = f"{GREEN}>>> [BUY] DIP ACTIVE! <<<"
            if oi_chg < 0: status += f" (LIQUIDATION FLUSH CONFIRMED){RESET}"
            else: status += f" (OI RISING - CAUTION){RESET}"
            print(f"{BOLD}{status}{RESET}")
        elif price >= btc_sell:
            print(f"{RED}{BOLD}>>> [SELL] RIP ACTIVE! <<<{RESET}")
        else:
            print(f"Status: {YELLOW}Neutral{RESET}")
    else:
        print(f"BTC Status: {RED}Waiting for Anchor Data...{RESET}")

    print("-" * 65)

    # 2. PAXG Status
    paxg_ref = fetch_ref_price("PAXGUSDT", 0)
    if paxg_ref:
        price, oi, funding = fetch_market_data("PAXGUSDT")
        paxg_buy = paxg_ref - PAXG_OFFSET
        
        print(f"{BOLD}PAXGUSDT (Anchor: Sat 12:00 AM){RESET}")
        print(f"Anchor: ${paxg_ref:,.2f} | Current: ${price:,.2f}")
        print(f"Funding Rate: {YELLOW}{funding:.4%}{RESET} | OI: {oi:,.2f}")
        
        if price <= paxg_buy:
            print(f"{GREEN}{BOLD}>>> [BUY] DIP ACTIVE! <<<{RESET}")
        else:
            print(f"Status: {YELLOW}Neutral{RESET}")
    else:
        print(f"PAXG Status: {RED}Waiting for Anchor Data...{RESET}")

    print("-" * 65)
    print(f"{CYAN}Next update in 30 seconds... (Ctrl+C to stop){RESET}")

if __name__ == "__main__":
    while True:
        try:
            monitor()
        except Exception as e:
            print(f"{RED}Monitor Error: {e}{RESET}")
        time.sleep(30)
