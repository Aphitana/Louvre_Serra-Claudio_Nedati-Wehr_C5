from utils import charger_fichier
import random

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")
    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme
    return "{}"

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print(f"{enigme['titre']}, {enigme['question']}")
    for essai in range(3):
        saisie = input("Saissisez le code à trois chiffres : ").strip()
        if saisie == enigme["reponse"]:
            detective["score"] += 10
            print("Code correcte !")
            return True
        else:
            print(f"Code refusé ({2 - essai} tentative(s) restante(s)).")
            print(enigme['indice'])
    print("Vous forcez la porte avec un pied-de-biche")
    detective["score"] -= 10
    return False
