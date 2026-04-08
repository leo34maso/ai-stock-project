from pathlib import Path
from datetime import date
import sys
import pandas as pd
import yfinance as yf

def format_market_cap(value):
    if value is None:
        return None
    if value >= 1_000_000_000_000:
        return f"{value / 1_000_000_000_000:.2f}T"
    elif value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.2f}B"
    elif value >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"
    else:
        return str(value)

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "data" / "malkiel_watchlist.csv"

def load_watchlist() -> pd.DataFrame:
    return pd.read_csv(csv_path)

def save_watchlist(df: pd.DataFrame) -> None:
    df.to_csv(csv_path, index=False)

def safe_get(info: dict, keys: list[str]):
    for key in keys:
        value = info.get(key)
        if value is not None:
            return value
    return None

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python scripts/enrich_stock.py TICKER")
        sys.exit(1)

    ticker = sys.argv[1].upper().strip()
    today = str(date.today())

    df = load_watchlist()

    if ticker not in df["ticker"].astype(str).str.upper().values:
        print(f"{ticker} is not in the watchlist.")
        sys.exit(1)

    stock = yf.Ticker(ticker)
    info = stock.info

    market_cap = safe_get(info, ["marketCap"])
    price = safe_get(info, ["currentPrice", "regularMarketPrice"])
    pe_ratio = safe_get(info, ["trailingPE", "forwardPE"])
    sector = safe_get(info, ["sector"])

    row_index = df[df["ticker"].astype(str).str.upper() == ticker].index[0]

    if pd.isna(df.at[row_index, "market_cap"]) or df.at[row_index, "market_cap"] == "":
        df.at[row_index, "market_cap"] = format_market_cap(market_cap)

    if pd.isna(df.at[row_index, "price"]) or df.at[row_index, "price"] == "":
        df.at[row_index, "price"] = price

    if pd.isna(df.at[row_index, "pe_ratio"]) or df.at[row_index, "pe_ratio"] == "":
        df.at[row_index, "pe_ratio"] = pe_ratio

    if (pd.isna(df.at[row_index, "sector"]) or df.at[row_index, "sector"] == "") and sector:
        df.at[row_index, "sector"] = sector

    df.at[row_index, "last_updated"] = today

    save_watchlist(df)

    print(f"Enriched {ticker}")
    print(f"Market Cap: {market_cap}")
    print(f"Price: {price}")
    print(f"P/E Ratio: {pe_ratio}")
    print(f"Sector: {sector}")

if __name__ == "__main__":
    main()