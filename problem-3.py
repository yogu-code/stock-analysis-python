# Find Divergence in RSI (Positive and Negative)

import yfinance as yf
import ta

N=2
MIN_PRICE_DIFF = 0.01  # 1% minimum price difference
MIN_RSI_DIFF   = 2.0   # 2 points minimum RSI difference

ticker = yf.Ticker("RELIANCE.NS")
df = ticker.history(start="2000-01-01", end="2026-06-02", interval="1wk")

df["RSI"] = ta.momentum.RSIIndicator(df["Close"], window=14).rsi()


df["SwingHigh"] = df["High"] == df["High"].rolling(window=2*N+1, center=True).max()
df["SwingLow"]  = df["Low"]  == df["Low"].rolling(window=2*N+1, center=True).min()
df["RSI_High"]  = df["RSI"]  == df["RSI"].rolling(window=2*N+1, center=True).max()
df["RSI_Low"]   = df["RSI"]  == df["RSI"].rolling(window=2*N+1, center=True).min()


swing_lows  = df[df["SwingLow"]  & df["RSI_Low"]].copy()
swing_highs = df[df["SwingHigh"] & df["RSI_High"]].copy()

bullish_divergences = []
bearish_divergences = []

# Bullish: compare consecutive swing lows
for i in range(1, len(swing_lows)):
    prev = swing_lows.iloc[i - 1]
    curr = swing_lows.iloc[i]

    price_lower_low = curr["Low"] < prev["Low"] * (1 - MIN_PRICE_DIFF)
    rsi_higher_low  = curr["RSI"] > prev["RSI"] + MIN_RSI_DIFF

    if price_lower_low and rsi_higher_low:
        bullish_divergences.append({
            "date"       : curr.name,
            "prev_date"  : prev.name,
            "prev_price" : round(prev["Low"], 2),
            "curr_price" : round(curr["Low"], 2),
            "prev_rsi"   : round(prev["RSI"], 2),
            "curr_rsi"   : round(curr["RSI"], 2),
        })


# Bearish: compare consecutive swing highs
for i in range(1, len(swing_highs)):
    prev = swing_highs.iloc[i - 1]
    curr = swing_highs.iloc[i]

    price_higher_high = curr["High"] > prev["High"] * (1 + MIN_PRICE_DIFF)
    rsi_lower_high    = curr["RSI"]  < prev["RSI"] - MIN_RSI_DIFF

    if price_higher_high and rsi_lower_high:
        bearish_divergences.append({
            "date"       : curr.name,
            "prev_date"  : prev.name,
            "prev_price" : round(prev["High"], 2),
            "curr_price" : round(curr["High"], 2),
            "prev_rsi"   : round(prev["RSI"], 2),
            "curr_rsi"   : round(curr["RSI"], 2),
        })

print("=== Bullish Divergences ===")
for d in bullish_divergences:
    print(f"{d['prev_date'].date()} → {d['date'].date()} | "
          f"Price: {d['prev_price']} → {d['curr_price']} (lower low) | "
          f"RSI: {d['prev_rsi']} → {d['curr_rsi']} (higher low)")

print("\n=== Bearish Divergences ===")
for d in bearish_divergences:
    print(f"{d['prev_date'].date()} → {d['date'].date()} | "
          f"Price: {d['prev_price']} → {d['curr_price']} (higher high) | "
          f"RSI: {d['prev_rsi']} → {d['curr_rsi']} (lower high)")