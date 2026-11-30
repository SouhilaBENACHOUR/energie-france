import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw/consolidated_consumption")
OUT = Path("data/interim/consolidated_consumption_flat.csv")


def main():
    rows = []
    for path in sorted(RAW_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        # One block per file, with a list of half-hourly values
        for block in data["consolidated_power_consumption"]:
            for v in block["values"]:
                rows.append({
                    "start_date": v["start_date"],
                    "end_date": v["end_date"],
                    "value_mw": v["value"],
                    "status": v.get("status"),
                    "updated_date": v.get("updated_date"),
                    "source_file": path.name,
                })

    df = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)

    # Observations only: nothing is corrected here
    print("Rows:", len(df))
    print("First date:", df["start_date"].min())
    print("Last date:", df["start_date"].max())
    print("Duplicated dates:", df.duplicated(subset=["start_date"]).sum())
    print("Missing values:", df["value_mw"].isna().sum())
    print("\nStatus counts:")
    print(df["status"].value_counts(dropna=False).to_string())
    print()
    print(df.head())


if __name__ == "__main__":
    main()