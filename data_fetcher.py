# data_fetcher.py

import yfinance as yf

def fetch_data(symbol, period="1y"):
    df = yf.download(symbol, period=period, progress=False)

    # 🔥 FIX: flatten columns if multi-index
    if isinstance(df.columns, tuple) or hasattr(df.columns, 'levels'):
        df.columns = df.columns.get_level_values(0)

    df.dropna(inplace=True)
    return df
