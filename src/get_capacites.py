import os
import requests
import pandas as pd

KEY = os.environ["RTE_KEY"]
URL = "https://digital.iservices.rte-france.com/open_api/generation_installed_capacities/v1/capacities_per_production_type"

# jeton d'accès
tok = requests.post("https://digital.iservices.rte-france.com/token/oauth/",
                    headers={"Authorization": f"Basic {KEY}"}).json()["access_token"]

lignes = []
for annee in range(2019, 2027):
    r = requests.get(URL, headers={"Authorization": f"Bearer {tok}"},
                     params={"start_date": f"{annee}-01-01T00:00:00+01:00",
                             "end_date": f"{annee+1}-01-01T00:00:00+01:00"})
    print(annee, r.status_code)
    if r.status_code != 200:
        print(r.text[:300])
        continue
    for bloc in r.json()["capacities_per_production_type"]:
        for v in bloc["values"]:
            lignes.append({"annee": annee, "filiere": v["type"], "capacite_mw": v["value"]})

df = pd.DataFrame(lignes)
df.to_csv("data/interim/rte_capacites.csv", index=False)
print(df.shape)
print(df.head(15))
