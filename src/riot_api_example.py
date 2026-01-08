import os
import time
import json
from pathlib import Path

import requests

# -----------------------------
# Configuration
# -----------------------------

# Clé API Riot : lue depuis la variable d'environnement RIOT_API_KEY
# ou à remplacer en dur si besoin.
API_KEY = "RGAPI-26b66ad5-a546-4089-9e17-f3c40f0dc7a4"

# Routing (à adapter si besoin)
REGION_ROUTING = "europe"   # pour Match-V5 : europe, americas, asia, sea
PLATFORM_ROUTING = "euw1"   # pour Summoner-V4 : euw1, na1, kr, ...
HEADERS = {"X-Riot-Token": API_KEY}

# Dossier de sortie pour les JSON bruts
DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)


# -----------------------------
# Fonctions API
# -----------------------------

def get_summoner_by_name(name: str):
    """
    Récupère les informations de base d'un joueur (summoner)
    à partir de son nom d'invocateur.
    """
    url = f"https://{PLATFORM_ROUTING}.api.riotgames.com/lol/summoner/v4/summoners/by-name/{name}"
    resp = requests.get(url, headers=HEADERS)
    print("[DEBUG] Code HTTP summoner:", resp.status_code)
    print("[DEBUG] Réponse brute:", resp.text[:300])
    resp.raise_for_status()
    return resp.json()


def get_match_ids_by_puuid(puuid: str, count: int = 5):
    """
    Récupère une liste d'IDs de matchs récents pour un joueur donné (via son PUUID).
    """
    url = f"https://{REGION_ROUTING}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"
    params = {"count": count}
    resp = requests.get(url, headers=HEADERS, params=params)
    resp.raise_for_status()
    return resp.json()


def get_match_detail(match_id: str):
    """
    Récupère les détails complets d'un match à partir de son ID.
    """
    url = f"https://{REGION_ROUTING}.api.riotgames.com/lol/match/v5/matches/{match_id}"
    resp = requests.get(url, headers=HEADERS)
    resp.raise_for_status()
    return resp.json()


def save_json(data: dict, filepath: Path):
    """
    Sauvegarde un dictionnaire Python au format JSON avec indentation.
    """
    with filepath.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# -----------------------------
# Script principal (exemple)
# -----------------------------

if __name__ == "__main__":
    summoner_name = "Caps"  # ou un autre pseudo EUW

    print(f"[INFO] Récupération des infos du joueur : {summoner_name}")
    try:
        summoner = get_summoner_by_name(summoner_name)
    except requests.HTTPError as e:
        print(f"[ERREUR] Impossible de récupérer le joueur '{summoner_name}': {e}")
        exit(1)

    puuid = summoner["puuid"]
    print(f"[INFO] PUUID du joueur : {puuid}")

    print("[INFO] Récupération des IDs de matchs récents...")
    try:
        match_ids = get_match_ids_by_puuid(puuid, count=3)
    except requests.HTTPError as e:
        print(f"[ERREUR] Impossible de récupérer les IDs de matchs : {e}")
        exit(1)

    print(f"[INFO] {len(match_ids)} matchs trouvés. Téléchargement des détails...")

    for mid in match_ids:
        print(f"  - Téléchargement du match {mid}")
        try:
            match_data = get_match_detail(mid)
        except requests.HTTPError as e:
            print(f"    [ERREUR] Impossible de récupérer le match {mid} : {e}")
            continue

        out_path = DATA_DIR / f"{mid}.json"
        save_json(match_data, out_path)
        print(f"    [OK] Match sauvegardé dans {out_path}")

        time.sleep(0.2)

    print("[INFO] Terminé.")