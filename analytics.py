import pandas as pd
import numpy as np


def calculate_daily_returns(df):
    return df["Close"].pct_change()


def calculate_cumulative_returns(df):
    daily_returns = calculate_daily_returns(df)

    cumulative_returns = (
        1 + daily_returns
    ).cumprod() - 1

    return cumulative_returns


def calculate_volatility(df):

    returns = calculate_daily_returns(df)

    volatility = returns.std() * np.sqrt(252)

    return volatility


def add_moving_averages(df):

    df["MA50"] = (
        df["Close"]
        .rolling(50)
        .mean()
    )

    df["MA200"] = (
        df["Close"]
        .rolling(200)
        .mean()
    )

    return df


def calculate_max_drawdown(df):

    cumulative = (
        df["Close"] /
        df["Close"].iloc[0]
    )

    running_max = cumulative.cummax()

    drawdown = (
        cumulative -
        running_max
    ) / running_max

    return drawdown.min()


def calculate_sharpe_ratio(
        df,
        risk_free_rate=0.05):

    returns = calculate_daily_returns(df)

    annual_return = (
        returns.mean()
        * 252
    )

    annual_volatility = (
        returns.std()
        * np.sqrt(252)
    )

    sharpe = (
        annual_return -
        risk_free_rate
    ) / annual_volatility

    return sharpe


def get_stock_summary(df):

    return {
        "Annual Volatility":
            calculate_volatility(df),

        "Max Drawdown":
            calculate_max_drawdown(df),

        "Sharpe Ratio":
            calculate_sharpe_ratio(df),

        "Total Return":
            calculate_cumulative_returns(df)
            .iloc[-1]
    }