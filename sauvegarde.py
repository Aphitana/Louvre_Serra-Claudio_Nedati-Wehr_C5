import time
import os
from utils import charger_fichier, chemin, ecrire_json

def verifier():
    if not os.path.exists(chemin("sauvegarde.json")):
        return False
    donnees = charger_fichier("sauvegarde.json")
    if "detective" not in donnees or donnees["detective"] is None:
        return False
    if "contexte" not in donnees or donnees["contexte"] is None:
        return False
    if "verite" not in donnees or donnees["verite"] is None:
        return False
    return True

def charger():
    donnees = charger_fichier("sauvegarde.json")
    detective = donnees["detective"]
    contexte = donnees["contexte"]
    verite = donnees["verite"]
    load = (detective, contexte, verite,)
    return load


def sauvegarder(detective, contexte, verite):
    date_heure_save = time.strftime("%d/%m/%Y %H:%M:%S")
    save = {}
    save["detective"] = detective
    save["contexte"] = contexte
    save["verite"] = verite
    save["sauvegarde_le"] = date_heure_save
    ecrire_json(save, "sauvegarde.json")

def effacer():
    erase = {}
    erase["detective"] = None
    erase["contexte"] = None
    erase["verite"] = None
    erase["sauvegarde_le"] = None
    ecrire_json(erase, "sauvegarde.json")


