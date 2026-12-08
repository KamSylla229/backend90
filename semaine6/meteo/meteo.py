import truststore
truststore.inject_into_ssl()
import requests
import time
import logging 


MAX_TENTATIVES = 3
PAUSE_SECONDES = 5

logging.basicConfig(                
    filename="meteo.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

logging.info("Démarrage du script météo")


url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 6.37, "longitude": 2.42, "current": "temperature_2m,relative_humidity_2m,wind_speed_10m", "timezone": "Africa/Lagos"}

reussi = False

for tentative in range(1,MAX_TENTATIVES +1):
    try:
        reponse = requests.get(url, params=params, timeout=10)
        if reponse.status_code == 200:
            donnees = reponse.json()
            actuel = donnees["current"]
            logging.info(f"Cotonou — {actuel['time']} : {actuel['temperature_2m']} °C, humidité {actuel['relative_humidity_2m']} %, vent {actuel['wind_speed_10m']} km/h")
            reussi = True
            break
        else:
            logging.error(f"Erreur : code {reponse.status_code}")
    except requests.exceptions.RequestException as erreur:
        logging.warning(f"Tentative {tentative}/{MAX_TENTATIVES} échouée : {erreur}")
    time.sleep(PAUSE_SECONDES)

if not reussi:
    logging.error(f"Échec après {MAX_TENTATIVES} tentatives, abandon.")