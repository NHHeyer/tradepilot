
import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="TradePilot",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("TradePilot")
st.sidebar.caption("Open Source Trading Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Trading Journal",
        "FTMO Risk Manager",
        "Market Intelligence",
        "Economic News"
    ]
)

if "trades" not in st.session_state:
    st.session_state.trades = []

df = pd.DataFrame(st.session_state.trades)

if page == "Dashboard":
    st.title("TradePilot Dashboard")
    st.caption("Trading performance overview")

    total = len(df)
    profit = df["Profit"].sum() if total else 0
    winrate = (
        (df["Profit"] > 0).mean() * 100
        if total else 0
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Profit / Loss", f"${profit:,.2f}")
    c2.metric("Win Rate", f"{winrate:.1f}%")
    c3.metric("Total Trades", total)

    st.subheader("Cumulative Profit / Loss")

    if total:
        ordered = df.sort_values("Date")
        st.line_chart(
            ordered["Profit"].cumsum().reset_index(drop=True)
        )
    else:
        st.info("Add your first trade to get started.")

elif page == "Trading Journal":
    st.title("Trading Journal")

    with st.form("new_trade"):
        trade_date = st.date_input("Date", date.today())
        symbol = st.selectbox(
            "Instrument",
            ["EURUSD", "GBPUSD", "USDJPY",
             "XAUUSD", "NAS100", "US30", "Other"]
        )
        direction = st.selectbox(
            "Direction", ["Buy", "Sell"]
        )
        profit = st.number_input("Net Profit / Loss ($)")
        notes = st.text_area("Trading Notes")

        if st.form_submit_button("Save Trade"):
            st.session_state.trades.append({
                "Date": str(trade_date),
                "Symbol": symbol,
                "Direction": direction,
                "Profit": profit,
                "Notes": notes
            })
            st.success("Trade saved.")
            st.rerun()

    if not df.empty:
        st.dataframe(df, use_container_width=True)

        st.download_button(
            "Export Trading Journal",
            df.to_csv(index=False),
            "tradepilot_trades.csv",
            "text/csv"
        )

elif page == "FTMO Risk Manager":
    st.title("Prop Firm Risk Manager")
    st.caption("Manual risk monitoring prototype")

    balance = st.number_input(
        "Initial Account Balance ($)",
        min_value=1.0,
        value=100000.0
    )

    daily_limit = st.number_input(
        "Daily Loss Limit (%)",
        min_value=0.1,
        max_value=100.0,
        value=5.0
    )

    max_limit = st.number_input(
        "Maximum Loss Limit (%)",
        min_value=0.1,
        max_value=100.0,
        value=10.0
    )

    daily_loss = st.number_input(
        "Current Daily Loss ($)",
        min_value=0.0
    )

    total_loss = st.number_input(
        "Current Total Loss ($)",
        min_value=0.0
    )

    daily_budget = balance * daily_limit / 100
    total_budget = balance * max_limit / 100

    c1, c2 = st.columns(2)

    c1.metric(
        "Remaining Daily Loss Budget",
        f"${daily_budget - daily_loss:,.2f}"
    )

    c2.metric(
        "Remaining Maximum Loss Budget",
        f"${total_budget - total_loss:,.2f}"
    )

    if daily_loss >= daily_budget or total_loss >= total_budget:
        st.error("Configured loss limit reached.")
    else:
        st.success("Within configured loss limits.")

    st.warning(
        "This prototype uses manually entered values. "
        "It does not verify official FTMO rules, "
        "floating losses or daily reset times."
    )

elif page == "Market Intelligence":
    st.title("Market Intelligence")
    st.info("AI-powered market analysis is planned.")

elif page == "Economic News":
    st.title("Economic News")
    st.info("Economic calendar and news integration are planned.")

st.sidebar.divider()
st.sidebar.caption("TradePilot v0.1.0")
st.sidebar.caption("MIT License | Open Source")
