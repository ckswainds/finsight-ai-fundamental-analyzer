import streamlit as st
import yfinance as yf
import pandas as pd
import os
import json
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Stock Fundamental Analysis",
    page_icon="📈",
    layout="wide",
)

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)


# ── Helpers ───────────────────────────────────────────────────────────────────

def save_df(df: pd.DataFrame, ticker: str, label: str) -> str:
    """Save a DataFrame as CSV and return the file path."""
    filename = f"{ticker}_{label}.csv"
    path = os.path.join(DATA_DIR, filename)
    df.to_csv(path)
    return path


def save_json(data: dict, ticker: str, label: str) -> str:
    """Save a dict as JSON and return the file path."""
    filename = f"{ticker}_{label}.json"
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)
    return path


def fetch_and_store(ticker: str):
    """
    Fetch fundamental data for *ticker* via yfinance and persist to disk.
    Returns a summary dict of saved files + preview DataFrames.
    """
    stock = yf.Ticker(ticker)
    saved_files = []
    previews = {}

    # 1. Company info / key statistics
    info = stock.info
    if info:
        path = save_json(info, ticker, "info")
        saved_files.append(path)

    # 2. Historical price data (1 year, daily)
    hist = stock.history(period="1y")
    if not hist.empty:
        path = save_df(hist, ticker, "historical_prices")
        saved_files.append(path)
        previews["Historical Prices (1Y)"] = hist.tail(10)

    # 3. Income statement
    income_stmt = stock.income_stmt
    if not income_stmt.empty:
        path = save_df(income_stmt, ticker, "income_statement")
        saved_files.append(path)
        previews["Income Statement"] = income_stmt

    # 4. Balance sheet
    balance_sheet = stock.balance_sheet
    if not balance_sheet.empty:
        path = save_df(balance_sheet, ticker, "balance_sheet")
        saved_files.append(path)
        previews["Balance Sheet"] = balance_sheet

    # 5. Cash flow statement
    cashflow = stock.cashflow
    if not cashflow.empty:
        path = save_df(cashflow, ticker, "cashflow")
        saved_files.append(path)
        previews["Cash Flow"] = cashflow

    # 6. Quarterly financials
    quarterly_income = stock.quarterly_income_stmt
    if not quarterly_income.empty:
        path = save_df(quarterly_income, ticker, "quarterly_income_stmt")
        saved_files.append(path)

    quarterly_balance = stock.quarterly_balance_sheet
    if not quarterly_balance.empty:
        path = save_df(quarterly_balance, ticker, "quarterly_balance_sheet")
        saved_files.append(path)

    quarterly_cashflow = stock.quarterly_cashflow
    if not quarterly_cashflow.empty:
        path = save_df(quarterly_cashflow, ticker, "quarterly_cashflow")
        saved_files.append(path)

    # 7. Analyst recommendations
    try:
        recs = stock.recommendations
        if recs is not None and not recs.empty:
            path = save_df(recs, ticker, "recommendations")
            saved_files.append(path)
            previews["Analyst Recommendations"] = recs.tail(10)
    except Exception:
        pass

    # 8. Major holders
    try:
        holders = stock.major_holders
        if holders is not None and not holders.empty:
            path = save_df(holders, ticker, "major_holders")
            saved_files.append(path)
    except Exception:
        pass

    # 9. Institutional holders
    try:
        inst_holders = stock.institutional_holders
        if inst_holders is not None and not inst_holders.empty:
            path = save_df(inst_holders, ticker, "institutional_holders")
            saved_files.append(path)
            previews["Institutional Holders"] = inst_holders.head(10)
    except Exception:
        pass

    # 10. Dividends & splits
    dividends = stock.dividends
    if not dividends.empty:
        path = save_df(dividends.to_frame(), ticker, "dividends")
        saved_files.append(path)

    splits = stock.splits
    if not splits.empty:
        path = save_df(splits.to_frame(), ticker, "splits")
        saved_files.append(path)

    return info, saved_files, previews


# ── UI ────────────────────────────────────────────────────────────────────────

st.title("📈 Stock Fundamental Analysis")
st.markdown("Enter a stock ticker to fetch and store its fundamental data using **yfinance**.")

st.divider()

col1, col2 = st.columns([2, 1])
with col1:
    ticker_input = st.text_input(
        "Stock Ticker Symbol",
        placeholder="e.g. AAPL, MSFT, RELIANCE.NS, TCS.NS",
        help="Use Yahoo Finance ticker format. For Indian stocks append `.NS` (NSE) or `.BO` (BSE).",
    ).strip().upper()

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    fetch_btn = st.button("🔍 Fetch & Store Data", use_container_width=True, type="primary")

# ── Fetch ─────────────────────────────────────────────────────────────────────
if fetch_btn:
    if not ticker_input:
        st.warning("⚠️ Please enter a ticker symbol.")
    else:
        with st.spinner(f"Fetching data for **{ticker_input}** …"):
            try:
                info, saved_files, previews = fetch_and_store(ticker_input)

                if not info or info.get("trailingPegRatio") is None and info.get("symbol") is None:
                    st.error(f"❌ Could not find data for ticker **{ticker_input}**. Please verify the symbol.")
                else:
                    st.success(f"✅ Data for **{ticker_input}** fetched and saved to `{DATA_DIR}/` folder!")

                    # ── Company snapshot ──────────────────────────────────────
                    st.subheader("🏢 Company Snapshot")
                    snap_cols = st.columns(4)

                    snap_fields = [
                        ("longName",        "Company",         snap_cols[0]),
                        ("sector",          "Sector",          snap_cols[1]),
                        ("industry",        "Industry",        snap_cols[2]),
                        ("country",         "Country",         snap_cols[3]),
                        ("marketCap",       "Market Cap",      snap_cols[0]),
                        ("trailingPE",      "P/E (TTM)",       snap_cols[1]),
                        ("priceToBook",     "P/B Ratio",       snap_cols[2]),
                        ("dividendYield",   "Dividend Yield",  snap_cols[3]),
                        ("fiftyTwoWeekHigh","52W High",        snap_cols[0]),
                        ("fiftyTwoWeekLow", "52W Low",         snap_cols[1]),
                        ("currentPrice",    "Current Price",   snap_cols[2]),
                        ("currency",        "Currency",        snap_cols[3]),
                    ]

                    for key, label, col in snap_fields:
                        val = info.get(key, "N/A")
                        if isinstance(val, float):
                            if key == "marketCap":
                                val = f"{val/1e9:.2f} B"
                            elif key == "dividendYield":
                                val = f"{val*100:.2f} %" if val else "N/A"
                            else:
                                val = f"{val:.2f}"
                        col.metric(label, val if val else "N/A")

                    st.divider()

                    # ── Saved files ───────────────────────────────────────────
                    st.subheader("💾 Saved Files")
                    for fp in saved_files:
                        st.markdown(f"- `{fp}`")

                    st.divider()

                    # ── Data previews ─────────────────────────────────────────
                    st.subheader("🔎 Data Previews")
                    for title, df in previews.items():
                        with st.expander(f"📄 {title}", expanded=False):
                            st.dataframe(df, use_container_width=True)

                    st.caption(f"Data fetched at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

            except Exception as e:
                st.error(f"❌ An error occurred: {e}")

# ── Sidebar: previously stored tickers ───────────────────────────────────────
with st.sidebar:
    st.header("📁 Stored Data")
    st.markdown(f"All files are saved in the **`{DATA_DIR}/`** folder.")

    if os.path.exists(DATA_DIR):
        files = sorted(os.listdir(DATA_DIR))
        if files:
            tickers_stored = sorted({f.split("_")[0] for f in files if "_" in f})
            st.markdown(f"**{len(tickers_stored)} ticker(s) stored:**")
            for t in tickers_stored:
                t_files = [f for f in files if f.startswith(t + "_")]
                with st.expander(f"🗂 {t} ({len(t_files)} files)"):
                    for tf in t_files:
                        st.markdown(f"- `{tf}`")
        else:
            st.info("No data stored yet.")
    
    st.divider()
    st.markdown("**Datasets fetched per ticker:**")
    st.markdown("""
- 📊 Historical Prices (1Y)
- 📃 Income Statement (Annual + Quarterly)
- 🏦 Balance Sheet (Annual + Quarterly)
- 💵 Cash Flow (Annual + Quarterly)
- 🧾 Company Info / Key Stats
- 📬 Analyst Recommendations
- 👥 Major & Institutional Holders
- 💰 Dividends & Splits
    """)