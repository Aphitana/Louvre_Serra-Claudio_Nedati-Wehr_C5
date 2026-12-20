import __main__
from jeu import debuter_enquete

import time


def titre():
    print("-"*20)
    print("Le mystère du Louvre")
    print("-"*20)


def main():
    nom_saisi = ""
    nom_saisi = input("Saisissez le nom du detective : ").strip()
    while nom_saisi == "":
        nom_saisi = input("Saisissez le nom du detective : ").strip()
    detective =  {"nom": nom_saisi, "chapitre": 1, "score": 0, "suspects_identifies": [], "indices_trouves": []}
    titre()
    print("Préparation de l'enquête...", "\n")
    time.sleep(5)
    print(f"L'enquête commence, Détective {nom_saisi} !", "\n")
    debuter_enquete(detective)
main()

