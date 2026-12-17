import json


def _lire_personnages(nom_fichier):
    fichier = open(nom_fichier, "r", encoding="utf-8")
    donnees = json.load(fichier)
    fichier.close()

    personnage = []
    for i in donnees:
        tuple_personnages = (i["code"], i["nom"], i["role"])
        personnage.append(tuple_personnages)

    return tuple(personnage)

VISITEURS = _lire_personnages("data/visiteurs.json")
EMPLOYES = _lire_personnages("data/employes.json")

CODES = {}
for code, nom, _ in VISITEURS:
    CODES[code] = nom
for code, nom, _ in EMPLOYES:
    CODES[code] = nom

