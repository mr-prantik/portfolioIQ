import plotly.graph_objects as go


def plot_price_ma(df):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["Close"],
            name="Close"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["MA50"],
            name="MA50"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["MA200"],
            name="MA200"
        )
    )

    return fig


def plot_cumulative_returns(
        cumulative_returns):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=cumulative_returns.index,
            y=cumulative_returns,
            name="Returns"
        )
    )

    return fig