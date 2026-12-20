from utils import charger_fichier
import personnages

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    liste = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        liste.append("I08")
    return liste

def _cibles(role, verite):
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]
    type_affaire = verite["type_affaire"]

    implique = []
    innocente = []
    if role in ["contournement_alarme", "temoignage_contradictoire"]:
        if complice is not None:
            implique.append(complice)
        else:
            if coupable is not None:
                implique.append(coupable)
    elif role in ["empreinte_gants", "chronologie_trou"]:
        if coupable is not None:
            implique.append(coupable)
    elif role == "extrait_camera":
        if type_affaire == 'mise_en_scene':
            if piege is not None:
                implique.append(piege)
        else:
            if coupable is not None:
                implique.append(coupable)
    elif role == "mise_en_scene":
        if piege is not None:
            implique.append(piege)
    elif role == 'alibi_solide':
        for code,_,_ in VISITEURS:
            if code !=



