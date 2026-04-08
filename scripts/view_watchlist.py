from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "data" / "malkiel_watchlist.csv"

print("Looking for file at:")
print(csv_path)

df = pd.read_csv(csv_path)

print("\n--- Malkiel Watchlist ---\n")
print(df)