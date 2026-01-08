import json
from pathlib import Path

import pandas as pd

# Chemin vers le fichier sample
BASE_DIR = Path(__file__).resolve().parents[1]
SAMPLE_PATH = BASE_DIR / "data" / "raw" / "sample_match.json"

def load_sample_match():
    with SAMPLE_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

if __name__ == "__main__":
    match = load_sample_match()

    info = match["info"]
    game_duration_sec = info["gameDuration"]
    game_duration_min = game_duration_sec / 60

    print(f"ID du match : {match['metadata']['matchId']}")
    print(f"Durée du match : {game_duration_min:.1f} minutes")
    print(f"Mode de jeu : {info['gameMode']}")
    print(f"Queue ID : {info['queueId']} (ex: 420 = Ranked Solo)")

    # Récupérer les infos d'équipe (teams)
    teams = info["teams"]
    blue_team = next(t for t in teams if t["teamId"] == 100)
    red_team = next(t for t in teams if t["teamId"] == 200)

    print("\nRésultat du match :")
    print(f" - Équipe bleue (teamId=100) : {'victoire' if blue_team['win'] else 'défaite'}")
    print(f" - Équipe rouge (teamId=200) : {'victoire' if red_team['win'] else 'défaite'}")

    print("\nObjectifs :")
    print(f" - Bleu : {blue_team['objectives']['dragon']['kills']} dragons, "
          f"{blue_team['objectives']['baron']['kills']} barons, "
          f"{blue_team['objectives']['tower']['kills']} tours")
    print(f" - Rouge : {red_team['objectives']['dragon']['kills']} dragons, "
          f"{red_team['objectives']['baron']['kills']} barons, "
          f"{red_team['objectives']['tower']['kills']} tours")

    # Exemple : construire un DataFrame participants pour montrer la structure
    participants = pd.DataFrame(info["participants"])
    print("\nParticipants (extrait) :")
    print(participants[["teamId", "summonerName", "championName", "kills", "deaths", "assists", "win"]])