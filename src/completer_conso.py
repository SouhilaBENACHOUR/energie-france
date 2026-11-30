import os, time
from datetime import timedelta
import requests
import pandas as pd

KEY = os.environ["RTE_KEY"]
URL = "https://digital.iservices.rte-france.com/open_api/consumption/v1/short_term"
FICHIER = "data/interim/rte_conso_realisee.csv"

def jeton():
    return requests.post("https://digital.iservices.rte-france.com/token/oauth/",
                         headers={"Authorization": f"Basic {KEY}"}).json()["access_token"]

df = pd.read_csv(FICHIER)
jours = pd.to_datetime(df.datetime, utc=True).dt.tz_convert("Europe/Paris").dt.normalize()
compte = jours.value_counts()

# tous les jours de la période, et ceux qui ont moins de 90 valeurs (= trou)
tous = pd.date_range("2019-01-01", "2026-03-31", freq="D", tz="Europe/Paris")
manquants = [j for j in tous if compte.get(j, 0) < 90]
print("jours incomplets :", len(manquants))

tok = jeton()
nouvelles = []
for j in manquants:
    params = {"type": "REALISED",
              "start_date": j.strftime("%Y-%m-%dT00:00:00%z")[:-2] + ":00",
              "end_date": (j + timedelta(days=2)).strftime("%Y-%m-%dT00:00:00%z")[:-2] + ":00"}
    for essai in range(3):                       # jusqu'à 3 essais si erreur serveur
        r = requests.get(URL, headers={"Authorization": f"Bearer {tok}"}, params=params)
        if r.status_code == 401:
            tok = jeton(); continue
        if r.status_code == 200:
            for bloc in r.json()["short_term"]:
                for v in bloc["values"]:
                    nouvelles.append({"datetime": v["start_date"], "conso_mw": v["value"]})
            break
        time.sleep(2)
    print(j.date(), r.status_code)
    time.sleep(0.5)

df = pd.concat([df, pd.DataFrame(nouvelles)]).drop_duplicates("datetime").sort_values("datetime")
df.to_csv(FICHIER, index=False)
print(df.shape, df.datetime.min(), df.datetime.max())
