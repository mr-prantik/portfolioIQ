import numpy as np
import pandas as pd


def get_close_prices(df):
    """
    Always return a 1D Series of close prices.
    Works with both normal and MultiIndex yfinance outputs.
    """

    close = df["Close"]

    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]

    return close


def calculate_daily_returns(df):

    close = get_close_prices(df)

    return close.pct_change()


def calculate_cumulative_returns(df):

    returns = calculate_daily_returns(df)

    cumulative = (1 + returns).cumprod() - 1

    return cumulative


def calculate_volatility(df):

    returns = calculate_daily_returns(df)

    volatility = returns.std() * np.sqrt(252)

    return float(volatility)


def add_moving_averages(df):

    close = get_close_prices(df)

    df = df.copy()

    df["MA50"] = close.rolling(50).mean()

    df["MA200"] = close.rolling(200).mean()

    return df


def calculate_max_drawdown(df):

    close = get_close_prices(df)

    cumulative = close / close.iloc[0]

    running_max = cumulative.cummax()

    drawdown = (cumulative - running_max) / running_max

    return float(drawdown.min())


def calculate_sharpe_ratio(
    df,
    risk_free_rate=0.05
):

    returns = calculate_daily_returns(df)

    annual_return = returns.mean() * 252

    annual_volatility = returns.std() * np.sqrt(252)

    sharpe = (
        annual_return - risk_free_rate
    ) / annual_volatility

    return float(sharpe)


def get_stock_summary(df):

    cumulative_returns = calculate_cumulative_returns(df)

    annual_vol = calculate_volatility(df)
    max_dd = calculate_max_drawdown(df)
    sharpe = calculate_sharpe_ratio(df)
    total_return = cumulative_returns.iloc[-1]

    return {
        "Annual Volatility": annual_vol,
        "Max Drawdown": max_dd,
        "Sharpe Ratio": sharpe,
        "Total Return": total_return
    }