import os
import json

def chemin(nom):
    return 'data/'+nom


def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as fichier:
        return json.load(fichier)


def ecrire_json(donnees, nom):



def noter_au_journal(message):



def remplacer_rapport(contenu):




def trier(scores):