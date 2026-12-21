import random  # Importe le module standard pour le tirage aléatoire

def liste_mots(fichier: str) -> list:
    """Lit un fichier texte et retourne une liste de mots valides de 5 lettres.
    entree: fichier (str) - chemin vers le fichier texte contenant les mots (fichier inclus dans le meme dossier ou sous dossier)
    sortie: mots (list) - liste des mots valides de 5 lettres"""
    assert type(fichier) == str, "La variable entrée n'est pas une chaîne de caractères"

# Ouvre le fichier dictionnaire en lecture seule (UTF-8) et le ferme automatiquement à la fin du bloc
    with open(fichier, "r", encoding="utf-8") as fichier:
        # Construit un tuple immuable contenant uniquement les mots valides de 5 lettres sans accents ni symboles
        mots = tuple(
            ligne.strip().lower()  # Supprime les espaces/retours à la ligne et passe en minuscules
            for ligne in fichier  # Parcourt le fichier ligne par ligne (économe en mémoire)
            if len(ligne.strip()) == 5  # Garde seulement les chaînes de 5 caractères
            and ligne.strip().isascii()  # Rejette les caractères hors ASCII (accents, ligatures...)
            and ligne.strip().isalpha()  # Garde uniquement des lettres (exclut chiffres, tirets, symboles)
        )
    return mots

mots = liste_mots("dict.txt")
print(mots)  # Affiche le tuple des mots valides pour vérification
# Tire un mot au hasard dans le tuple (un tuple est déjà une séquence compatible avec random.choice)
mot_secret = random.choice(mots)
print(mot_secret)  # Affiche le mot choisi pour vérification
print(len(mots))  # Affiche le nombre de mots valides pour vérification
