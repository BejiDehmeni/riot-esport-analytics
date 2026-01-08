import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Chemin vers le fichier sample_match.json
BASE_DIR = Path(__file__).resolve().parents[1]
SAMPLE_PATH = BASE_DIR / "data" / "raw" / "sample_match.json"

def load_sample_match():
    with SAMPLE_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

if __name__ == "__main__":
    match = load_sample_match()
    info = match["info"]

    # Construire un DataFrame avec les participants
    participants = pd.DataFrame(info["participants"])

    # On va tracer un barplot "Kills par joueur"
    plt.figure(figsize=(6, 4))
    plt.bar(participants["summonerName"], participants["kills"], color=["blue", "blue", "red"])
    plt.title("Kills par joueur – SAMPLE_MATCH_1")
    plt.xlabel("Joueur")
    plt.ylabel("Nombre de kills")
    plt.xticks(rotation=20)
    plt.tight_layout()

    # Affichage de la figure
    plt.show()