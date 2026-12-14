from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = Path(__file__).parent / "portfolio.csv"

st.set_page_config(
    page_title="Stock Portfolio Analyzer",
    page_icon="📈",
    layout="wide",
)

st.title("Stock Portfolio Analyzer")
st.caption("All holdings and prices are simulated USD data for educational use. They are not live market quotes.")
st.warning(
    "Simulated data: this dashboard uses fictional prices from `portfolio.csv`. "
    "Do not treat these figures as investment advice or real market values."
)


@st.cache_data
def load_portfolio(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, comment="#")
    df["Invested (USD)"] = df["Number of Shares"] * df["Average Purchase Price (USD)"]
    df["Current Value (USD)"] = df["Number of Shares"] * df["Current Price (USD)"]
    df["Profit / Loss (USD)"] = df["Current Value (USD)"] - df["Invested (USD)"]
    df["Return (%)"] = (df["Profit / Loss (USD)"] / df["Invested (USD)"]) * 100
    return df


try:
    portfolio = load_portfolio(DATA_PATH)
except FileNotFoundError:
    st.error("Could not find `portfolio.csv`. Place it in the same folder as `app.py`.")
    st.stop()

total_invested = portfolio["Invested (USD)"].sum()
current_value = portfolio["Current Value (USD)"].sum()
total_pnl = current_value - total_invested
overall_return = (total_pnl / total_invested) * 100 if total_invested else 0.0

st.subheader("Portfolio snapshot")
metric_cols = st.columns(4)
metric_cols[0].metric("Total amount invested", f"${total_invested:,.2f}")
metric_cols[1].metric("Current portfolio value", f"${current_value:,.2f}")
metric_cols[2].metric(
    "Total profit or loss",
    f"${total_pnl:,.2f}",
    delta=f"{overall_return:.2f}%",
)
metric_cols[3].metric("Overall percentage return", f"{overall_return:.2f}%")

st.subheader("Holdings")
sort_option = st.selectbox(
    "Sort holdings",
    (
        "Highest profit to lowest",
        "Lowest profit to highest",
        "Alphabetically (A–Z by ticker)",
    ),
)

if sort_option == "Highest profit to lowest":
    sorted_holdings = portfolio.sort_values("Profit / Loss (USD)", ascending=False)
elif sort_option == "Lowest profit to highest":
    sorted_holdings = portfolio.sort_values("Profit / Loss (USD)", ascending=True)
else:
    sorted_holdings = portfolio.sort_values("Ticker", ascending=True, key=lambda s: s.str.upper())

display_cols = [
    "Ticker",
    "Company Name",
    "Sector",
    "Number of Shares",
    "Average Purchase Price (USD)",
    "Current Price (USD)",
    "Invested (USD)",
    "Current Value (USD)",
    "Profit / Loss (USD)",
    "Return (%)",
]
st.dataframe(
    sorted_holdings[display_cols].style.format(
        {
            "Average Purchase Price (USD)": "${:,.2f}",
            "Current Price (USD)": "${:,.2f}",
            "Invested (USD)": "${:,.2f}",
            "Current Value (USD)": "${:,.2f}",
            "Profit / Loss (USD)": "${:,.2f}",
            "Return (%)": "{:.2f}%",
        }
    ),
    use_container_width=True,
    hide_index=True,
)

chart_left, chart_right = st.columns(2)

sector_allocation = (
    portfolio.groupby("Sector", as_index=False)["Current Value (USD)"]
    .sum()
    .sort_values("Current Value (USD)", ascending=False)
)
allocation_fig = px.pie(
    sector_allocation,
    names="Sector",
    values="Current Value (USD)",
    title="Portfolio allocation by sector (simulated)",
    hole=0.35,
)
allocation_fig.update_traces(textposition="inside", textinfo="percent+label")
chart_left.plotly_chart(allocation_fig, use_container_width=True)

returns_fig = px.bar(
    sorted_holdings,
    x="Ticker",
    y="Profit / Loss (USD)",
    color="Profit / Loss (USD)",
    color_continuous_scale=["#c0392b", "#ecf0f1", "#27ae60"],
    title="Profit or loss by holding (simulated, USD)",
)
returns_fig.update_layout(
    coloraxis_showscale=False,
    xaxis={"categoryorder": "array", "categoryarray": sorted_holdings["Ticker"].tolist()},
)
chart_right.plotly_chart(returns_fig, use_container_width=True)
