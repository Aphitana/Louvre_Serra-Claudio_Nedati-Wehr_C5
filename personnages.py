import json


def _lire_personnage(nom_fichier):
    fichier = open(nom_fichier, "r", encoding="utf-8")
    donnees = json.load(fichier)
    fichier.close()

    personnage = []
    for i in donnees:
        tuple_personnage = (i["code"], i["nom"], i["role"])
        personnage.append(tuple_personnage)

    return tuple(personnage)

VISITEURS = _lire_personnage("data/visiteurs.json")
EMPLOYES = _lire_personnage("data/employes.json")

CODES =
