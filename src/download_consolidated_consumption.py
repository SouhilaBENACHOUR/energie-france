import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

from rte_token import get_token

URL = (
    "https://digital.iservices.rte-france.com/open_api/"
    "consolidated_consumption/v1/consolidated_power_consumption"
)
OUT_DIR = Path("data/raw/consolidated_consumption")
PARIS = ZoneInfo("Europe/Paris")

START = (2019, 1)   # first month to download
END = (2026, 4)     # stop before this month


def month_starts(start, end):
    # Yield the first day of each month, from start to end (excluded)
    year, month = start
    while (year, month) < end:
        yield year, month
        month += 1
        if month == 13:
            year, month = year + 1, 1


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    token = get_token("RTE_AUTH_CONSOLIDATED_CONSUMPTION")

    months = list(month_starts(START, END)) + [END]
    for (y1, m1), (y2, m2) in zip(months[:-1], months[1:]):
        out = OUT_DIR / f"{y1}-{m1:02d}.json"
        if out.exists():
            print(out.name, "already downloaded, skipped")
            continue

        # isoformat() gives the right offset (+01:00 in winter, +02:00 in summer)
        params = {
            "start_date": datetime(y1, m1, 1, tzinfo=PARIS).isoformat(),
            "end_date": datetime(y2, m2, 1, tzinfo=PARIS).isoformat(),
        }
        response = requests.get(
            URL, headers={"Authorization": f"Bearer {token}"}, params=params
        )
        if response.status_code != 200:
            print(out.name, "-> ERROR", response.status_code, response.text[:300])
            break

        out.write_text(response.text, encoding="utf-8")
        n = len(response.json()["consolidated_power_consumption"][0]["values"])
        print(out.name, "-> OK,", n, "values")
        time.sleep(1)  # be polite with the API


if __name__ == "__main__":
    main()