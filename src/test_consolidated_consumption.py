import json
from pathlib import Path

import requests

from rte_token import get_token

URL = (
    "https://digital.iservices.rte-france.com/open_api/"
    "consolidated_consumption/v1/consolidated_power_consumption"
)

token = get_token("RTE_AUTH_CONSOLIDATED_CONSUMPTION")

# One week in winter 2022-2023, as a test
params = {
    "start_date": "2023-01-09T00:00:00+01:00",
    "end_date": "2023-01-16T00:00:00+01:00",
}
response = requests.get(URL, headers={"Authorization": f"Bearer {token}"}, params=params)
print("Status:", response.status_code)
if response.status_code != 200:
    print(response.text[:500])
    raise SystemExit

# Save the raw answer
out = Path("data/raw/test_consolidated_consumption.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(response.text, encoding="utf-8")

# We don't know the format yet: print the structure
data = response.json()
print("Top-level keys:", list(data.keys()))
for key, blocks in data.items():
    print(key, "->", len(blocks), "block(s)")
    first = blocks[0]
    print("Block keys:", list(first.keys()))
    print("Number of values:", len(first["values"]))
    print("First value:", first["values"][0])