"""
Oriol PIQUERAS PIRIS - Mathieu LETESSIER CASTILLO
v2.1
Ce script a pour vocation de créer un jeu de wordle, 
l'objectif est de chosir un mot aléatoire pour le faire deviner au joueur en un nombre minimal 
d'essai, chaque tour on lui indique les lettres innexistantes, mal placées et bien placées

"""

import random

liste_mots = [
    "ARBRE", "AVION", "BALLE", "BIJOU", "BLANC",
    "BOIRE", "BOITE", "BRAVO", "BRUIT", "CABLE",
    "CADRE", "CARTE", "CHAMP", "CHIEN", "CHOSE",
    "CLAIR", "COEUR", "CORDE", "CRIME", "DANSE",
    "DENTS", "DOIGT", "DROIT", "ECOLE", "ECRAN",
    "ETANG", "FAIRE", "FEMME", "FLEUR", "FORCE",
    "FORME", "FROID", "FRUIT", "GARDE", "GENOU",
    "GLACE", "GRAND", "HERBE", "HEURE", "HOMME",
    "IMAGE", "JAMBE", "JAUNE", "JOUER", "JUSTE",
    "LAMPE", "LARGE", "LIVRE", "NUAGE", "ZEBRE"
] #affectation de la liste des mots la variable liste_mots

def choisir_mot(liste: list) -> str:
    """
    cette fonction a pour vocation de choisir un mot aléatoire dans la liste des mots
    entrée: liste de mots
    sortie: mot aléatoire
    """

    assert type(liste) == list, "La variable entrée n'est pas une liste"

    return random.choice(liste)

def verifier_mot(mot: str, mot_a_deviner: str) -> list:
    """
    cette fonction a pour vocation de vérifier le mot entré par le joueur
    entrée: mot entré par le joueur, mot à deviner
    sortie: liste des lettres bien placées, mal placées et innexistantes
    """

    assert type(mot) == str, "La variable entrée n'est pas une chaîne de caractères"
    assert type(mot_a_deviner) == str, "La variable entrée n'est pas une chaîne de caractères"

    lettres_bien_placees = []
    lettres_mal_placees = []
    lettres_innexistantes = []

    for i in range(len(mot)):
        if mot[i] == mot_a_deviner[i]:
            lettres_bien_placees.append(mot[i])
            lettres_mal_placees.append(None)
            lettres_innexistantes.append(None)
        elif mot[i] in mot_a_deviner:
            lettres_mal_placees.append(mot[i])
            lettres_bien_placees.append(None)
            lettres_innexistantes.append(None)
        else:
            lettres_innexistantes.append(mot[i])
            lettres_bien_placees.append(None)
            lettres_mal_placees.append(None)

    return [lettres_bien_placees, lettres_mal_placees, lettres_innexistantes]


vert = '\033[92m'
jaune = '\033[93m'
rouge = '\033[91m'
reset = '\033[0m'
    

input("Bienvenue dans le jeu du Wordle !\nLe but du jeu est de deviner un mot de 5 lettres en un minimum d'essais.\nChaque tour, vous recevrez des indications sur les lettres bien placées, mal placées et innexistantes.\nAppuyez sur Entrée pour commencer le jeu...")
user_input = str(input("Veuillez entrer un mot de 5 lettres : ")).upper()
while len(user_input) != 5 or type(user_input) != str:
  print("Le mot doit contenir 5 lettres et être un texte. Veuillez réessayer.")
  user_input = str(input("Veuillez entrer un mot de 5 lettres : ")).upper()

mot_a_deviner = choisir_mot(liste_mots)
print(verifier_mot(user_input, mot_a_deviner) ,"-",mot_a_deviner)
print("Lettres bien placées : ", vert, verifier_mot(user_input, mot_a_deviner)[0], reset)
print("Lettres mal placées : ", jaune, verifier_mot(user_input, mot_a_deviner)[1], reset)
print("Lettres innexistantes : ", rouge, verifier_mot(user_input, mot_a_deviner)[2], reset)

mot_a_deviner = choisir_mot(liste_mots)
resultat = verifier_mot(user_input, mot_a_deviner)
bien, mal, absentes = resultat[0], resultat[1], resultat[2]

mot_colore = ""
for i in range(len(user_input)):
    if bien[i] is not None:
        mot_colore += vert + bien[i] + reset
    elif mal[i] is not None:
        mot_colore += jaune + mal[i] + reset
    else:
        mot_colore += rouge + absentes[i] + reset

print(resultat, "-", mot_a_deviner)
print("Résultat :", mot_colore)
