# sector_strength.py

from data_fetcher import fetch_data
import pandas as pd

def calculate_sector_strength(sector_symbols, index_symbol):
    index_df = fetch_data(index_symbol, "3mo")
    index_return = (index_df['Close'].iloc[-1] / index_df['Close'].iloc[0]) - 1

    results = []

    for sector, symbol in sector_symbols.items():
        df = fetch_data(symbol, "3mo")

        if len(df) < 10:
            continue  # skip bad data

        sector_return = (df['Close'].iloc[-1] / df['Close'].iloc[0]) - 1
        relative_strength = sector_return - index_return

        results.append({
            "Sector": sector,
            "Return (%)": round(sector_return * 100, 2),
            "RelativeStrength (%)": round(relative_strength * 100, 2)
        })

    return (
        pd.DataFrame(results)
        .sort_values("RelativeStrength (%)", ascending=False)
        .reset_index(drop=True)
    )
