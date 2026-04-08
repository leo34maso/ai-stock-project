from pathlib import Path
from datetime import date
import sys
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "data" / "malkiel_watchlist.csv"

required_columns = [
    "ticker",
    "company_name",
    "sector",
    "market_cap",
    "price",
    "pe_ratio",
    "revenue_growth",
    "earnings_growth",
    "debt_to_equity",
    "gross_margin",
    "free_cash_flow",
    "thesis",
    "risks",
    "malkiel_score",
    "status",
    "date_added",
    "last_updated",
]

def load_watchlist() -> pd.DataFrame:
    if csv_path.exists():
        df = pd.read_csv(csv_path)
    else:
        df = pd.DataFrame(columns=required_columns)
    return df

def save_watchlist(df: pd.DataFrame) -> None:
    df.to_csv(csv_path, index=False)

def main() -> None:
    if len(sys.argv) < 4:
        print('Usage: python scripts/add_stock.py TICKER "Company Name" "Sector"')
        sys.exit(1)

    ticker = sys.argv[1].upper().strip()
    company_name = sys.argv[2].strip()
    sector = sys.argv[3].strip()
    today = str(date.today())

    df = load_watchlist()

    if "ticker" in df.columns and ticker in df["ticker"].astype(str).str.upper().values:
        print(f"{ticker} is already in the watchlist.")
        sys.exit(0)

    new_row = {
        "ticker": ticker,
        "company_name": company_name,
        "sector": sector,
        "market_cap": "",
        "price": "",
        "pe_ratio": "",
        "revenue_growth": "",
        "earnings_growth": "",
        "debt_to_equity": "",
        "gross_margin": "",
        "free_cash_flow": "",
        "thesis": "",
        "risks": "",
        "malkiel_score": "",
        "status": "watching",
        "date_added": today,
        "last_updated": today,
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    save_watchlist(df)

    print(f"Added {ticker} - {company_name} to the Malkiel watchlist.")

if __name__ == "__main__":
    main()