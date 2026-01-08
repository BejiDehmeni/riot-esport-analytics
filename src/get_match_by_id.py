import requests
import json
from pathlib import Path

API_KEY = "TA_MÊME_CLE_VALIDE_QUE_DANS_test_key.py"
HEADERS = {"X-Riot-Token": API_KEY}
REGION_ROUTING = "europe"  # pour EUW

# Exemple d'ID de match (à remplacer par un ID réel plus tard)
MATCH_ID = "EUW1_1234567890"

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

def get_match_detail(match_id: str):
    url = f"https://{REGION_ROUTING}.api.riotgames.com/lol/match/v5/matches/{match_id}"
    resp = requests.get(url, headers=HEADERS)
    print("[DEBUG] Code HTTP match:", resp.status_code)
    print("[DEBUG] Début de la réponse:", resp.text[:300])
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    try:
        match_data = get_match_detail(MATCH_ID)
    except requests.HTTPError as e:
        print(f"[ERREUR] Impossible de récupérer le match {MATCH_ID}: {e}")
        raise

    out_path = DATA_DIR / f"{MATCH_ID}.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(match_data, f, ensure_ascii=False, indent=2)

    print(f"[INFO] Match sauvegardé dans {out_path}")