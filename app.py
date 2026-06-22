import streamlit as st

from .data_loader import get_stock_data
from .analytics import *
from .charts import *

st.title("PortfolioIQ")

ticker = st.text_input(
    "Stock",
    "AAPL"
)

if st.button("Analyze"):

    df = get_stock_data(
        ticker,
        "2020-01-01",
        "2025-01-01"
    )

    df = add_moving_averages(df)

    summary = get_stock_summary(df)

    st.subheader("Metrics")

    for key, value in summary.items():
        st.write(key, value)

    st.plotly_chart(
        plot_price_ma(df)
    )

    cumulative = (
        calculate_cumulative_returns(df)
    )

    st.plotly_chart(
        plot_cumulative_returns(
            cumulative
        )
    )