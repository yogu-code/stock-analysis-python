#  Find Swing Low / Swing (Weekly TimeFrame) 

import yfinance as yf

N = 2 

ticker = yf.Ticker("RELIANCE.NS")
df = ticker.history(start="2024-01-01", end="2026-06-02", interval="1wk")

df["SwingHigh"] = df["High"] == df["High"].rolling(window=2*N+1, center=True).max()
df["SwingLow"]  = df["Low"]  == df["Low"].rolling(window=2*N+1, center=True).min()

# Print only the swing points
print("Swing Highs:")
print(df[df["SwingHigh"]][["High"]])

print("\nSwing Lows:")
print(df[df["SwingLow"]][["Low"]])