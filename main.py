"""
Oriol PIQUERAS PIRIS - Mathieu LETESSIER CASTILLO

Ce script a pour vocation de créer un jeu de wordle, 
l'objectif est de chosir un mot aléatoire pour le faire deviner au joueur en un nombre minimal 
d'essai, chaque tour on lui indique les lettres innexistantes, mal placées et bien placées

"""

import p5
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

def setup():
    p5.size(400, 300)


def draw():
    p5.background(240)
    


p5.run()
