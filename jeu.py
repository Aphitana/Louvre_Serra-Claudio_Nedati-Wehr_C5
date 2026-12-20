import random
import time
from utils import charger_fichier, noter_au_journal
from personnages import VISITEURS, EMPLOYES
from sauvegarde import verifier, charger, sauvegarder, effacer


def entrer():
    input("appuyer sur entrer pour commencer")

def _generer_partie():
    types = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]
    types_affaire = random.choice(types)
    visiteurs = ["VO1", "VO2", "VO3", "VO4", "VO5", "VO6", "VO7"]
    employes = ["EO1", "EO2", "EO3", "EO4", "EO5"]
    coupable_principal = None
    complice_voleur = None
    personne_innocente = None
    if types_affaire == "faux_vol":
        coupable_principal = None
        complice_voleur = None
        personne_innocente = None
    if types_affaire == "voleur_complice":
        coupable_principal = random.choice(visiteurs)
        complice_voleur = random.choice(employes)
        personne_innocente = None
    if types_affaire == "mise_en_scene":
        coupable_principal = random.choice(visiteurs)
        personne_innocente = random.choice(visiteurs)
        while coupable_principal == personne_innocente:
            personne_innocente = random.choice(visiteurs)
        complice_voleur = None
    if types_affaire == "voleur_unique":
        coupable_principal = random.choice(visiteurs)
        complice_voleur = None
        personne_innocente = None
    score_de_suspicion_initial =