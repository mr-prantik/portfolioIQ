import streamlit as st
from datetime import date

from portfolioiq.data_loader import get_stock_data
from portfolioiq.analytics import *
from portfolioiq.charts import *

st.set_page_config(
    page_title="PortfolioIQ",
    layout="wide"
)

st.title("PortfolioIQ")

ticker = st.text_input(
    "Stock Symbol",
    "AAPL"
)

if st.button("Analyze"):

    # df = get_stock_data(
    #     ticker,
    #     "2020-01-01",
    #     "2025-01-01"
    # )

    start_date = st.date_input(
    "Start Date",
    value=date(2020, 1, 1)
    )

    end_date = st.date_input(
        "End Date",
        value=date.today()
    )

    df = get_stock_data(
        ticker,
        start_date,
        end_date
    )

    if df.empty:
        st.error("No data found.")
        st.stop()

    df = add_moving_averages(df)

    summary = get_stock_summary(df)

    # DEBUG
    st.write("Summary:")
    st.write(summary)

    annual_vol = summary["Annual Volatility"]
    max_dd = summary["Max Drawdown"]
    sharpe = summary["Sharpe Ratio"]
    total_return = summary["Total Return"]

    # Force scalar conversion
    try:
        annual_vol = float(annual_vol)
    except:
        annual_vol = float(annual_vol.iloc[0])

    try:
        max_dd = float(max_dd)
    except:
        max_dd = float(max_dd.iloc[0])

    try:
        sharpe = float(sharpe)
    except:
        sharpe = float(sharpe.iloc[0])

    try:
        total_return = float(total_return)
    except:
        total_return = float(total_return.iloc[0])

    st.subheader("Performance Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Annual Volatility",
        f"{annual_vol:.2%}"
    )

    col2.metric(
        "Max Drawdown",
        f"{max_dd:.2%}"
    )

    col3.metric(
        "Sharpe Ratio",
        f"{sharpe:.2f}"
    )

    col4.metric(
        "Total Return",
        f"{total_return:.2%}"
    )

    st.plotly_chart(
        plot_price_ma(df),
        use_container_width=True
    )

    cumulative_returns = calculate_cumulative_returns(df)

    st.plotly_chart(
        plot_cumulative_returns(cumulative_returns),
        use_container_width=True
    )