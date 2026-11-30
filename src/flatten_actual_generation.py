import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw/actual_generation")
OUT = Path("data/interim/actual_generation_flat.csv")


def main():
    rows = []
    for path in sorted(RAW_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        # One block per production type, each with a list of hourly values
        for block in data["actual_generations_per_production_type"]:
            for v in block["values"]:
                rows.append({
                    "start_date": v["start_date"],
                    "end_date": v["end_date"],
                    "production_type": block["production_type"],
                    "value_mw": v["value"],
                    "updated_date": v.get("updated_date"),
                    "source_file": path.name,
                })

    df = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)

    # Observations only: nothing is corrected here
    print("Rows:", len(df))
    print("Production types:", df["production_type"].nunique())
    print("First date:", df["start_date"].min())
    print("Last date:", df["start_date"].max())
    dup = df.duplicated(subset=["start_date", "production_type"]).sum()
    print("Duplicated (date, type):", dup)
    print("Missing values:", df["value_mw"].isna().sum())
    print(df.head())


if __name__ == "__main__":
    main()