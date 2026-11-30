import json
from pathlib import Path

import requests

from rte_token import get_token

URL = (
    "https://digital.iservices.rte-france.com/open_api/"
    "actual_generation/v1/actual_generations_per_production_type"
)

token = get_token("RTE_AUTH_ACTUAL_GENERATION")

# One week in winter 2022-2023, as a test
params = {
    "start_date": "2023-01-09T00:00:00+01:00",
    "end_date": "2023-01-16T00:00:00+01:00",
}
response = requests.get(URL, headers={"Authorization": f"Bearer {token}"}, params=params)
print("Status:", response.status_code)
response.raise_for_status()

# Save the raw answer, never modified afterwards
out = Path("data/raw/test_actual_generation.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(response.text, encoding="utf-8")

# Quick look at what we got
data = response.json()["actual_generations_per_production_type"]
for block in data:
    print(block["production_type"], "->", len(block["values"]), "values")