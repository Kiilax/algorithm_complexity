#!/usr/bin/python3

import random
import argparse

# 
def genere_tableau(n, max):
    """
    Génère un tableau n entiers aléatoires entre 0 et 100
    :param n: nombre d'entiers
    :param max: valeur maximale des entiers
    """
    return [random.randint(0, max) for i in range(n)]


# Recherche séquentielle d'un élément dans un tableau
def recherche(tab, x):
    """
    Recherche séquentielle d'un élément dans un tableau
    :param tab: tableau d'entiers
    :param x: entier à rechercher
    """
    trouve = False
    for i in range(len(tab)):
        if tab[i] == x:
            trouve = True
    return trouve

# Main 
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("n", help="Taille du tableau", type=int)
    args = parser.parse_args()

    # Valeur maximale des éléments du tableau
    max = 100

    # Génère un tableau de taille n
    tab = genere_tableau(args.n, max)
    print(tab)

    # Recherche d'un élément aléatoire
    x = random.randint(0, max)
    print("Recherche de l'élément", x)
    if recherche(tab, x):
        print("L'élément", x, "a été trouvé")
    else:
        print("L'élément", x, "n'a pas été trouvé")

# Appel de la fonction main
if __name__ == "__main__":
    main()