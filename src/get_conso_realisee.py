import os, time
from datetime import datetime, timedelta
import requests
import pandas as pd

KEY = os.environ["RTE_KEY"]
URL = "https://digital.iservices.rte-france.com/open_api/consumption/v1/short_term"

def jeton():
    return requests.post("https://digital.iservices.rte-france.com/token/oauth/",
                         headers={"Authorization": f"Basic {KEY}"}).json()["access_token"]

tok = jeton()
debut, fin = datetime(2019, 1, 1), datetime(2026, 4, 1)
lignes = []
d = debut
while d < fin:
    d2 = min(d + timedelta(days=14), fin)
    params = {"type": "REALISED",
              "start_date": d.strftime("%Y-%m-%dT00:00:00+01:00"),
              "end_date": d2.strftime("%Y-%m-%dT00:00:00+01:00")}
    r = requests.get(URL, headers={"Authorization": f"Bearer {tok}"}, params=params)
    if r.status_code == 401:            # jeton expiré (~2 h) -> on en redemande un
        tok = jeton()
        continue
    print(d.date(), "->", d2.date(), r.status_code)
    if r.status_code != 200:
        print("   ", r.text[:200])
    else:
        for bloc in r.json()["short_term"]:
            for v in bloc["values"]:
                lignes.append({"datetime": v["start_date"], "conso_mw": v["value"]})
    d = d2
    time.sleep(0.5)                     # ne pas surcharger l'API

df = pd.DataFrame(lignes).drop_duplicates("datetime")
df.to_csv("data/interim/rte_conso_realisee.csv", index=False)
print(df.shape)
print("première date :", df.datetime.min())
print("dernière date :", df.datetime.max())
