import yfinance as yf

df = yf.download("AAPL")

print(df.tail())