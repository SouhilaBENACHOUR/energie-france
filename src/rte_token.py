import os
import sys

import requests
from dotenv import load_dotenv

TOKEN_URL = "https://digital.iservices.rte-france.com/token/oauth/"


def get_token(key_name):
    # Load the base64 credentials of the chosen application from .env
    load_dotenv()
    auth = os.getenv(key_name)
    if auth is None:
        raise ValueError(f"{key_name} not found in .env")

    response = requests.post(TOKEN_URL, headers={"Authorization": f"Basic {auth}"})
    response.raise_for_status()
    return response.json()["access_token"]


if __name__ == "__main__":
    # Usage: python src\rte_token.py RTE_AUTH_API1
    key_name = sys.argv[1]
    token = get_token(key_name)
    # Only print the beginning: the token is a secret too
    print(key_name, "-> Token OK:", token[:10], "...")