import random
import time
from utils import charger_fichier, noter_au_journal, ecrire_json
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
    score_de_base = {}
    for code in visiteurs:
        score_de_base[code] = random.randint(5,30)
    for code in employes:
        score_de_base[code] = random.randint(5,30)
    objets = charger_fichier("objets_voles.json")
    total = 0
    for objet in objets:
        total = total + objet["valeur_estimee"]
    verite = {"coupable_principal": coupable_principal, "complice": complice_voleur, "type_affaire": types_affaire,
              "innocente": personne_innocente, "vol_au_depart": total, "scores_de_base": score_de_base
              }
    ecrire_json(verite, "verite_partie.json")
    return verite

def _afficher_etat(detective, verite):
    detective = {}