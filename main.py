"""
Oriol PIQUERAS PIRIS - Mathieu LETESSIER CASTILLO

Ce script a pour vocation de créer un jeu de wordle,
l'objectif est de choisir un mot aléatoire pour le faire deviner au joueur en un nombre minimal
d'essais, chaque tour on lui indique les lettres inexistantes, mal placées et bien placées.
"""

import random #importation de la librairie random pour le choix aléatoire du mot à deviner

#definition des couleurs pour l'affichage dans le terminal
VERT = "\033[92m"
JAUNE = "\033[93m"
ROUGE = "\033[91m"
RESET = "\033[0m"


def charger_mots(chemin_fichier: str) -> tuple: #signature
    """Lit un fichier texte et retourne un tuple de mots valides de 5 lettres (MAJUSCULES).
    entree: chemin vers le fichier contenan les mots (fichier inclus dans le meme dossier ou sous dossier)
    sortie: tuple de mots valides de 5 lettres (MAJUSCULES)""" #doc
    
    assert type(chemin_fichier) == str, "La variable entrée n'est pas une chaîne de caractères" #precondition

    with open(chemin_fichier, "r", encoding="utf-8") as f: #ouverture du fichier en tant que f
        mots = tuple( #creation d'un tuple contenant les mots valides de 5 lettres
            mot 
            for ligne in f #parcours de chaque ligne du fichier
            for mot in [ligne.strip().upper()] #extraction du mot et conversion en majuscules
            if len(mot) == 5 and mot.isascii() and mot.isalpha() #verification que le mot est de 5 lettres, sans accents ni symboles
        )
    return mots #retourne le tuple de mots valides de 5 lettres (MAJUSCULES)


def choisir_mot(liste: tuple) -> str: #signature
    """Choisit un mot aléatoire dans le tuple.
    entree: tuple de mots valides de 5 lettres (MAJUSCULES)
    sortie: mot aléatoire du tuple"""
    assert type(liste) == tuple, "La variable entrée n'est pas un tuple" #precondition
    
    return random.choice(liste) #retourne un mot aléatoire du tuple de mots valides de 5 lettres (MAJUSCULES)


def verifier_mot(mot: str, mot_a_deviner: str) -> tuple: #signature
    """Compare le mot proposé au mot à deviner en respectant les occurrences (règle Wordle).
    entree: mot tenté par le joueur (str), mot à deviner (str)
    sortie:tuple contenant trois listes : lettres bien placées, lettres mal placées et lettres inexistantes"""#doc
    
    assert type(mot) == str, "La variable entrée n'est pas une chaîne de caractères" #precondition
    assert type(mot_a_deviner) == str, "La variable entrée n'est pas une chaîne de caractères" #precondition

    n = len(mot_a_deviner) #longueur du mot à deviner
    bien_placees = [None] * n #generaion de n éléments None pour les lettres bien placées
    mal_placees = [None] * n #generaion de n éléments None pour les lettres mal placées
    inexistantes = [None] * n #generaion de n éléments None pour les lettres inexistantes

    # trouver les lettres bien placées et compter les lettres restantes à placer
    restantes = list(mot_a_deviner)

    # Lettres bien placées
    for i in range(n):
        if mot[i] == mot_a_deviner[i]:
            bien_placees[i] = mot[i]
            restantes.remove(mot[i])

    # Lettres mal placées ou inexistantes
    for i in range(n):
        if bien_placees[i] != None:
            continue
        lettre = mot[i]
        if lettre in restantes:
            mal_placees[i] = lettre
            restantes.remove(lettre)
        else:
            inexistantes[i] = lettre

    return (bien_placees, mal_placees, inexistantes)


def jouer_wordle(liste: tuple) -> None:
    """Boucle principale du jeu tant que le mot n'est pas trouvé."""
    assert type(liste) == tuple, "La variable entrée n'est pas un tuple"

    input(
        "Bienvenue dans le jeu du Wordle !\n"
        "Le but du jeu est de deviner un mot de 5 lettres en un minimum d'essais.\n"
        "Chaque tour, vous recevrez des indications sur les lettres bien placées, mal placées et inexistantes.\n"
        "Appuyez sur Entrée pour commencer le jeu..."
    )

    mot_a_deviner = choisir_mot(liste)
    essais = 0
    user_input = ""

    while user_input != mot_a_deviner:
        user_input = input("Veuillez entrer un mot de 5 lettres : ").strip().upper()
        while not (len(user_input) == 5 and user_input.isascii() and user_input.isalpha()):
            print("Le mot doit contenir exactement 5 lettres ASCII (A-Z). Veuillez réessayer.")
            user_input = input("Veuillez entrer un mot de 5 lettres : ").strip().upper()

        essais += 1
        resultat = verifier_mot(user_input, mot_a_deviner)
        bien, mal, absentes = resultat[0], resultat[1], resultat[2]

        mot_colore = ""
        for i in range(len(user_input)):
            if bien[i] != None:
                mot_colore += VERT + bien[i] + RESET
            elif mal[i] != None:
                mot_colore += JAUNE + mal[i] + RESET
            else:
                mot_colore += ROUGE + absentes[i] + RESET

        print(resultat, "-", mot_a_deviner)
        print("Lettres bien placées :", VERT, bien, RESET)
        print("Lettres mal placées :", JAUNE, mal, RESET)
        print("Lettres inexistantes :", ROUGE, absentes, RESET)
        print("Résultat :", mot_colore)

    print(f"Bravo ! Vous avez trouvé le mot ({mot_a_deviner}) en {essais} essai(s).")


mots_valides = charger_mots("dict.txt")
jouer_wordle(mots_valides)
