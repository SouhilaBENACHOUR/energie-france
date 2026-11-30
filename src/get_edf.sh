#!/bin/bash
# Récupération des données EDF (opendata.edf.fr), sans clé.
# À lancer depuis la racine du projet : bash src/get_edf.sh

# créer le dossier des données brutes s'il n'existe pas
mkdir -p data/raw

# n°4 — historique des indisponibilités des moyens de production EDF (depuis 2015)
curl -L -o data/raw/edf_indispo_historique.csv \
  "https://opendata.edf.fr/api/explore/v2.1/catalog/datasets/historique-des-indisponibilites-des-moyens-de-production-de-edf-sa-depuis-2015/exports/csv?delimiter=%3B"

# n°5 — débit des rivières aux abords des centrales hydrauliques (depuis 2001)
curl -L -o data/raw/edf_rivieres.csv \
  "https://opendata.edf.fr/api/explore/v2.1/catalog/datasets/debit-des-rivieres-aux-abords-de-centrales-hydrauliques-depuis-2001/exports/csv?delimiter=%3B"

# afficher la taille des fichiers téléchargés
ls -lh data/raw/edf_*.csv
