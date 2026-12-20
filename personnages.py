from utils import charger_fichier


def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)

    personnage = []
    for i in donnees:
        tuple_personnages = (i["code"], i["nom"], i["role"])
        personnage.append(tuple_personnages)

    return tuple(personnage)

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}
for code, nom, _ in VISITEURS:
    CODES[code] = nom
for code, nom, _ in EMPLOYES:
    CODES[code] = nom

print(VISITEURS)
print(EMPLOYES)
print(CODES)