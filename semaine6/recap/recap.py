import json
import logging
import os
import smtplib
import time
from email.message import EmailMessage

import truststore
truststore.inject_into_ssl()

CHEMIN_TACHES = "C:/Users/DELL/Documents/backend90/semaine5/gestionnaire/taches.json"
SERVEUR_SMTP = "smtp.gmail.com"
PORT_SMTP = 465
MAX_TENTATIVES = 3
PAUSE_SECONDES = 5

logging.basicConfig(
    filename="recap.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def construire_recap(taches):
    a_faire = []
    for tache in taches:
        if tache["fait"] == False:
            a_faire.append(tache)

    if len(a_faire) == 0:
        return "Aucune tâche à faire aujourd'hui.\n"

    texte = "Tâches à faire : " + str(len(a_faire)) + "\n"
    for tache in a_faire:
        texte += "- " + str(tache["id"]) + " - " + tache["titre"] + "\n"
    return texte


def charger_taches(chemin):
    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except FileNotFoundError:
        return []


def envoyer_email(sujet, contenu):
    adresse = os.environ.get("GMAIL_ADRESSE")
    mot_de_passe = os.environ.get("GMAIL_MDP")
    if adresse is None or mot_de_passe is None:
        logging.error("GMAIL_ADRESSE ou GMAIL_MDP introuvable")
        return False

    message = EmailMessage()
    message["Subject"] = sujet
    message["From"] = adresse
    message["To"] = adresse
    message.set_content(contenu)

    try:
        with smtplib.SMTP_SSL(SERVEUR_SMTP, PORT_SMTP, timeout=10) as serveur:
            serveur.login(adresse, mot_de_passe)
            serveur.send_message(message)
    except (smtplib.SMTPException, OSError) as erreur:
        logging.error(f"Envoi échoué : {erreur}")
        return False

    logging.info("E-mail envoyé")
    return True


if __name__ == "__main__":
    logging.info("Démarrage")
    taches = charger_taches(CHEMIN_TACHES)
    recap = construire_recap(taches)

    reussi = False
    for tentative in range(1, MAX_TENTATIVES + 1):
        if envoyer_email("Mes tâches du jour", recap):
            reussi = True
            break
        logging.warning(f"Tentative {tentative}/{MAX_TENTATIVES} échouée")
        if tentative < MAX_TENTATIVES:
            time.sleep(PAUSE_SECONDES)

    if not reussi:
        logging.error(f"Échec après {MAX_TENTATIVES} tentatives, abandon.")