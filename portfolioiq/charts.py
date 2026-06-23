import plotly.graph_objects as go


def plot_price_ma(df):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["Close"],
            mode="lines",
            name="Close"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["MA50"],
            mode="lines",
            name="MA50"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.index,
            y=df["MA200"],
            mode="lines",
            name="MA200"
        )
    )

    fig.update_layout(
        title="Price & Moving Averages",
        xaxis_title="Date",
        yaxis_title="Price"
    )

    return fig


def plot_cumulative_returns(cumulative_returns):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=cumulative_returns.index,
            y=cumulative_returns,
            mode="lines",
            name="Cumulative Return"
        )
    )

    fig.update_layout(
        title="Cumulative Returns",
        xaxis_title="Date",
        yaxis_title="Return"
    )

    return fig