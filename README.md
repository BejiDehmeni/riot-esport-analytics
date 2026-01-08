# Analyse Big Data d'esport avec l'API Riot Games – Cas League of Legends

## 1. Contexte et objectifs

Ce projet illustre l'utilisation de l'API Riot Games Developer dans un contexte d'analyse Big Data appliquée à l'esport, et plus particulièrement à **League of Legends**.

Objectifs principaux :

- Explorer l'API Riot (League of Legends) et sa logique d'authentification (clé API, rate limiting).
- Mettre en place une **architecture de collecte** de données de matchs.
- Définir des **indicateurs descriptifs (KPI)** à partir des données de matchs :
  - Durée des matchs
  - Vainqueur (équipe bleue / équipe rouge)
  - Statistiques de joueurs (kills, deaths, assists, champion joué…)
- Esquisser une **approche prédictive** pour la prédiction de l’issue des matchs.

> Remarque : en environnement de développement, l’accès à certains endpoints (ex : Summoner-V4) est limité et retourne `403 Forbidden`. Le projet se concentre donc sur la **démarche** (architecture, scripts, KPI sur un exemple de match) plus que sur un gros volume de vraies données collectées.

---

## 2. Architecture technique (vue d’ensemble)

Chaîne de traitement :

**API Riot → Scripts Python → Fichiers JSON → Analyse (pandas) → KPI / Visualisation**

- **Source de données**
  - API Riot Games Developer – jeu : League of Legends
  - Endpoints ciblés :
    - `lol/status/v4/platform-data` : statut de la plateforme (test de la clé API)
    - `lol/summoner/v4/summoners/by-name/{summonerName}` : infos d’un joueur (renvoie 403 dans notre contexte)
    - `lol/match/v5/matches/{matchId}` : détails d’un match (structure utilisée dans le sample)

- **Ingestion**
  - Scripts Python dans `src/` :
    - `test_key.py` : vérifie que la clé API fonctionne (status 200).
    - `riot_api_example.py` : exemple de pipeline de collecte (récupération d’un joueur, puis de ses matchs) avec gestion des erreurs.
    - `simple_kpi_example.py` : calcule des KPI simples à partir d’un fichier JSON de match.

- **Stockage**
  - Données (ou exemples de données) stockées sous forme de JSON dans `data/raw/`.

- **Analyse**
  - Exemple fourni avec `simple_kpi_example.py` et `data/raw/sample_match.json` :
    - extraction de la durée du match,
    - identification de l’équipe gagnante,
    - tableau des participants (champion, kills, deaths, assists…).

---

## 3. Contenu du dépôt

```text
riot-esport-analytics/
│
├─ README.md                 # Présentation du projet et guide d'utilisation
├─ requirements.txt          # Dépendances Python
│
├─ src/
│   ├─ riot_api_example.py   # Exemple de script pour appeler l'API (Summoner-V4 + Match-V5)
│   ├─ test_key.py           # Test simple de la clé API sur /lol/status/v4/platform-data
│   └─ simple_kpi_example.py # Exemple de calcul de KPI sur un match JSON
│
├─ data/
│   └─ raw/
│       └─ sample_match.json # Exemple de match (structure inspirée de Match-V5)
│
└─ docs/
    └─ presentation_outline.md  # Plan de la présentation (optionnel)