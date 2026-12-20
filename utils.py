import os
import json


def chemin(nom):
    return 'data/'+nom


def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as fichier:
        return json.load(fichier)


def ecrire_json(donnees, nom):
    with open(chemin(nom), 'w', encoding='utf-8') as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)


def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")


def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"),  "w", encoding="utf-8") as fichier:
        fichier.write(contenu)


def trier(scores):
    L = []
    for code, score in scores.items():
        L.append((code, score))
    n = len(L)
    for i in range(n):
        for j in range(i + 1, n):
            if L[i][1] > L[j][1]:
                L[i], L[j] = L[j], L[i]
    return L
