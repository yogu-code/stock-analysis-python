# All time High price of Nifty 50 stocks along with Date. 

import yfinance as yf
import pandas as pd
from pathlib import Path

file_location = Path("/home/yogu/Work/interview-problem/data/ind_nifty50list (3).csv")
nifty_df = pd.read_csv(file_location)
print(f"Loaded {len(nifty_df)} symbols from {file_location}")
nifty50_symbols = [s + ".NS" for s in nifty_df["Symbol"].tolist()]

results = []

for symbol in nifty50_symbols:
    ticker = yf.Ticker(symbol)
    df = ticker.history(start="2000-01-01", end="2026-06-02", interval="1d", auto_adjust=False)

    if df.empty:
        print(f"No data: {symbol}")
        continue

    ath_idx   = df["High"].idxmax()  # date of max high
    ath_row   = df.loc[ath_idx]      # full row on that date

    results.append({
        "Symbol"        : symbol.replace(".NS", ""),
        "ATH Price (₹)" : round(ath_row["High"], 2),
        "ATH Date"      : ath_idx.date(),
        "Open on ATH"   : round(ath_row["Open"], 2),
        "Close on ATH"  : round(ath_row["Close"], 2),
        "Volume on ATH" : int(ath_row["Volume"]),
    })

result_df = pd.DataFrame(results)
result_df = result_df.sort_values("ATH Price (₹)", ascending=False).reset_index(drop=True)

print(result_df.to_string(index=False))