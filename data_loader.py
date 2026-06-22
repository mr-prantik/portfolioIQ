import yfinance as yf

def get_stock_data(ticker, start, end):
    df = yf.download(
        ticker,
        start=start,
        end=end,
        auto_adjust=True
    )

    return df


