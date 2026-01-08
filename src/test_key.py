import requests

API_KEY = "RGAPI-26b66ad5-a546-4089-9e17-f3c40f0dc7a4"
HEADERS = {"X-Riot-Token": API_KEY}

url = "https://euw1.api.riotgames.com/lol/status/v4/platform-data"

resp = requests.get(url, headers=HEADERS)

print("Status code :", resp.status_code)
print("Début de la réponse :")
print(resp.text[:300])