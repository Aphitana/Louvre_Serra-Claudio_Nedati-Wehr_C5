import __main__
import jeu

import time


def titre():
    print("-"*20)
    print("Le mystère du Louvre")
    print("-"*20)


def main():
    nom_saisi = ""
    nom_saisi = input("Saisissez le nom du detective ")
    detective =  {"nom": nom_saisi, "chapitre": 1, "score": 0, "suspects_identifies": [], "indices_trouves": []}
    print(detective)
    print("Préparation de l'enquête...")
    time.sleep(2)
    print("L'enquête commence !")
titre()
main()


