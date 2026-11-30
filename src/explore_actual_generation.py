import pandas as pd

df = pd.read_csv("data/interim/actual_generation_flat.csv")

# 1. Production types: how many rows, first and last date for each
print("=== Production types ===")
summary = df.groupby("production_type")["start_date"].agg(["count", "min", "max"])
print(summary.to_string())

# 2. Duplicates: show all rows involved
print("\n=== Duplicated (date, type) ===")
dup_mask = df.duplicated(subset=["start_date", "production_type"], keep=False)
dups = df[dup_mask].sort_values(["start_date", "production_type"])
print(dups[["start_date", "production_type", "value_mw", "source_file"]].to_string())