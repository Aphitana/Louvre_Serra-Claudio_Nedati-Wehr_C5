import random
import time
from utils import charger_fichier, noter_au_journal, ecrire_json
from personnages import VISITEURS, EMPLOYES, CODES
from sauvegarde import verifier, charger, sauvegarder, effacer
from indices import choisir_indices


def entrer():
    input("Appuyer sur entrer pour continuer...  ")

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
    print("--- État de l'enquête — " + f"Chapitre {detective['chapitre']}" + " ---")
    print(f"Score du détective : {detective['score']}")
    noms = []
    for code in detective['suspects_identifies']:
        noms.append(CODES[code])
    print(f"Suspects identifiés ({len(detective['suspects_identifies'])}/7) : {', '.join(noms)}")
    print(f"Indices trouvés ({len(detective['indices_trouves'])}/7) : {', '.join(detective['indices_trouves'])}")


def _chapitre1(detective, contexte, verite):
    print("="*65)
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("="*65, "\n")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever."
          " Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print(f"« Détective {detective['nom']}, il faut venir immédiatement ! Cette nuit, la Galerie"
          f" d'Apollon a été dérobée. Quatre pièces majeures ont disparu »", "\n")
    print("Liste des pièces disparues")
    bijoux = charger_fichier("objets_voles.json")
    for bijou in bijoux:
        print(f"  • {bijou['id']} — {bijou['nom']} — vitrine {bijou['vitrine']}, {bijou['emplacement']} — {bijou['valeur_estimee']} €  ")
    print(f"Valeur totale estimée : {verite['vol_au_depart']}", "\n")
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme"
          " neutralisé, et un personnel sous le choc. L'enquête commence. ")
    noter_au_journal('fin du chapitre 1')
    detective['chapitre'] = 2
    entrer()

def debuter_enquete(detective):
    reprendre = False
    if verifier():
        reponse = input("Voulez vous reprendre la partie ? OUI ou NON : ").strip().lower()
        while reponse not in ['oui', 'non']:
            reponse = input("Voulez vous reprendre la partie ? OUI ou NON : ").strip().lower()
        if reponse == 'oui':
            reprendre = True

    if reprendre:
        detective, contexte, verite = charger()
    else:
        verite = _generer_partie()
        contexte = {"interroges": []}
    if detective['chapitre'] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)


def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective['indices_trouves']:
        detective['indices_trouves'].append(code)