# Plan de présentation – Analyse Big Data d'esport avec l'API Riot Games (League of Legends)

## Slide 1 – Titre & Contexte

**Titre :**  
Analyse Big Data d'esport avec l'API Riot Games – Cas League of Legends

**Points clés :**
- Projet réalisé à partir de l'API Riot Games Developer (https://developer.riotgames.com/)
- Contexte : explosion des données dans l'esport (millions de matchs par saison)
- Jeu étudié : League of Legends
- Objectif général : montrer comment exploiter ces données pour produire des indicateurs (KPI) et préparer des analyses prédictives.

---

## Slide 2 – Objectifs du projet

**Objectif général :**
- Illustrer l'utilisation de l'API Riot dans une démarche d'analyse Big Data appliquée à l'esport.

**Objectifs spécifiques :**
- Collecter des données de matchs via l'API Riot (League of Legends).
- Définir et calculer des KPI descriptifs :
  - Nombre de matchs par région / file de jeu / saison.
  - Durée moyenne des matchs.
  - Taux de victoire par champion et par équipe (blue/red side).
- Proposer une architecture technique simple mais extensible.
- Esquisser une approche de **prédiction des résultats de matchs**.

---

## Slide 3 – Architecture de l’environnement

**Schéma global (à dessiner sur le slide) :**
Source (API Riot) → Ingestion (Python) → Stockage (JSON) → Analyse (pandas) → Visualisation (graphiques/dashboard)

**Éléments :**
- **Ingestion :** script Python (`riot_api_example.py`) qui appelle l'API Riot :
  - `Summoner-V4` pour récupérer les infos d'un joueur (puuid).
  - `Match-V5` pour récupérer les IDs de matchs et le détail des matchs.
- **Stockage :**
  - Fichiers JSON bruts dans `data/raw/`.
- **Traitement / Analyse (prévu) :**
  - Utilisation de `pandas` pour charger les JSON.
  - Calcul de KPI par match, par champion, par région.
- **Visualisation (prévue) :**
  - Graphiques avec `matplotlib` / `seaborn`.
  - Possibilité future d’un dashboard Streamlit.

---

## Slide 4 – Collecte des données (API Riot)

**Étapes :**
- Création d’un compte développeur sur https://developer.riotgames.com/.
- Génération d’une clé API (gratuite, avec limites de taux).
- Choix de la région :
  - `euw1` pour les joueurs européens, `europe` pour les matchs (Match-V5).

**Endpoints principaux utilisés :**
- `GET /lol/summoner/v4/summoners/by-name/{summonerName}`  
  → récupère les infos d’un joueur et son `puuid`.
- `GET /lol/match/v5/matches/by-puuid/{puuid}/ids`  
  → liste des IDs de matchs récents.
- `GET /lol/match/v5/matches/{matchId}`  
  → détails complets d’un match (participants, stats, vainqueur).

**Contraintes :**
- Limites de taux (ex : ~20 requêtes/s, 100 requêtes/minute).
- Clé de développement limitée dans le temps (24h, à régénérer).

---

## Slide 5 – KPI et analyse descriptive (concept)

**Exemples de KPI à calculer sur les matchs collectés :**

- **Par région / file de jeu :**
  - Nombre de matchs joués sur une période.
  - Durée moyenne des matchs.
- **Par champion :**
  - Taux de victoire (winrate).
  - Taux de sélection (pick rate).
- **Par équipe (blue vs red side) :**
  - Probabilité de victoire du blue side vs red side.
  - Nombre moyen de kills / deaths / assists.
- **Tendances possibles :**
  - Champions les plus efficaces dans certains rangs.
  - Différences entre régions (ex : EUW vs NA vs KR).

**Remarque :**
- Pour le rendu actuel, les KPI peuvent être illustrés sur un échantillon limité de matchs ou décrits comme une méthodologie.

---

## Slide 6 – Visualisation (exemples)

**Graphiques envisageables :**
- Histogramme de la **durée des matchs** :
  - Axe X : durée en minutes.
  - Axe Y : nombre de matchs.
- Barplot du **taux de victoire par champion** :
  - Top 10 champions avec le meilleur winrate.
- Comparaison **blue side vs red side** :
  - Taux de victoire global.
  - Différence moyenne de gold.

**Outils :**
- `matplotlib` / `seaborn` pour des graphiques statiques.
- (Plus tard) **Streamlit** pour créer un dashboard interactif.

---

## Slide 7 – Analyse prédictive (esquisse)

**Problématique :**
- Prédire quelle équipe (blue ou red) va gagner un match avant ou pendant la partie.

**Données d’entrée possibles (features) :**
- Composition des équipes (champions sélectionnés).
- Niveau moyen des joueurs (rang, MMR approximatif).
- Historique récent (winrate sur les X derniers matchs).
- En temps réel (plus tard) :
  - Gold difference à 10 minutes.
  - Nombre de kills, objectifs pris (dragons, tours, barons).

**Modèles envisagés :**
- Baseline : **Régression logistique**.
- Modèles plus complexes : **Random Forest**, **XGBoost**.

**État actuel du projet :**
- Définition du problème et des features.
- Pipeline général imaginé (collecte → features → train/test → métriques).
- Entraînement complet laissé pour une étape ultérieure.

---

## Slide 8 – Conclusion et perspectives

**Bilan :**
- Mise en place d’une architecture de collecte de données à partir de l’API Riot.
- Définition de KPI pertinents pour analyser les matchs de League of Legends.
- Esquisse d’un modèle prédictif pour les résultats de matchs.

**Limites actuelles :**
- Volume de données encore limité (clé de dev, temps de collecte).
- Analyse descriptive et prédictive à approfondir.

**Pistes d’amélioration :**
- Augmenter le volume de données (plus de joueurs, plus de régions).
- Intégrer des données externes (Twitch, PandaScore) pour enrichir l’analyse.
- Mettre en place un **dashboard** (Streamlit ou Grafana).
- Passer à une architecture Big Data (data lake, Spark) pour traiter des millions de matchs.

---

## Slide 9 – Références et lien GitHub

- **API Riot Games Developer :**  
  https://developer.riotgames.com/
- **Documentation League of Legends API :**  
  https://developer.riotgames.com/apis
- **Dépôt GitHub du projet :**  
  `<URL_DU_REPO_GITHUB>` (à compléter)