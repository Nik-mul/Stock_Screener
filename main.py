# main.py

from sector_strenght import calculate_sector_strength
from stock_scanner import scan_stocks

# Example sector ETFs / proxies
SECTOR_SYMBOLS = {
    "Banking": "^NSEBANK",
    "IT": "^CNXIT",
    "Energy": "^CNXENERGY",
    "Pharma": "^CNXPHARMA",
    "Metal": "^CNXMETAL"
}

SECTOR_STOCKS = {
    "Banking": ["HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS"],
    "IT": ["INFY.NS", "TCS.NS", "WIPRO.NS"],
    "Energy": ["RELIANCE.NS", "ONGC.NS"],
    "Pharma": ["SUNPHARMA.NS", "CIPLA.NS"],
    "Metal": ["TATASTEEL.NS", "JSWSTEEL.NS"]
}

sector_rank = calculate_sector_strength(SECTOR_SYMBOLS, "^NSEI")

top_sectors = sector_rank.head(2)['Sector'].tolist()

final_picks = []

for sector in top_sectors:
    final_picks.extend(scan_stocks(SECTOR_STOCKS[sector]))

print("\n🔥 FINAL TRADEABLE STOCKS 🔥")
for stock in final_picks:
    print(stock)
