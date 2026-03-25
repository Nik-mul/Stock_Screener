# stock_scanner.py

from data_fetcher import fetch_data
from indicators import rsi
from config import NEAR_52W_HIGH_PERCENT, MIN_VOLUME_MULTIPLIER

def scan_stocks(stock_list):
    selected = []

    for symbol in stock_list:
        df = fetch_data(symbol, "1y")

        high_52 = df['High'].max()
        last_price = df['Close'].iloc[-1]

        avg_volume = df['Volume'].mean()
        latest_volume = df['Volume'].iloc[-1]

        df['RSI'] = rsi(df['Close'])

        if (
            last_price >= NEAR_52W_HIGH_PERCENT * high_52
            and latest_volume >= MIN_VOLUME_MULTIPLIER * avg_volume
            and df['RSI'].iloc[-1] > 55
        ):
            selected.append({
                "Stock": symbol,
                "Price": round(last_price, 2),
                "52W_High": round(high_52, 2),
                "RSI": round(df['RSI'].iloc[-1], 2),
                "VolumeSpike": round(latest_volume / avg_volume, 2)
            })

    return selected
