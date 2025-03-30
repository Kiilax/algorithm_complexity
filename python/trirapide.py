# tri rapide

global read
global write
global compare

read = 0
write = 0
compare = 0

def partitionner(T, premier, dernier,  pivot):
    T[pivot], T[dernier] = T[dernier], T[pivot] # On place le pivot en dernière position
    j = premier # On initialise l'indice de la première valeur plus grande que le pivot
    for i in range(premier, dernier): # On parcourt le tableau
        read_array()
        compare_array()
        if T[i] <= T[dernier]: # Si la valeur est plus petite que le pivot
            T[i], T[j] = T[j], T[i] # On la place à gauche du pivot
            write_array()
            j += 1 # On incrémente l'indice de la première valeur plus grande que le pivot
    T[j], T[dernier] = T[dernier], T[j] # On replace le pivot à sa place
    return j # on retourne l'indice du pivot
    


def trirapide(T, premier, dernier):
    """
    Tri rapide d'un tableau d'entiers (version itérative)
    :param T: tableau d'entiers
    :param premier: indice du premier élément
    :param dernier: indice du dernier élément
    """
    assert type(T) == list, "Le tableau doit être une liste"
    assert type(premier) == int, "L'indice du premier élément doit être un entier"
    assert type(dernier) == int, "L'indice du dernier élément doit être un entier"

    # Utilisation d'une pile pour simuler la récursion
    stack = [(premier, dernier)]

    while stack:
        premier, dernier = stack.pop()
        if premier < dernier:
            pivot = partitionner(T, premier, dernier, premier)
            # Ajouter les sous-tableaux à la pile
            if pivot > premier:
                stack.append((premier, pivot - 1))
            if pivot < dernier:
                stack.append((pivot + 1, dernier))



def read_array():
    """
    incrémente la variable read à chaque fois que la fonction lit un entier
    """
    global read
    read += 1

def write_array():
    """
    incrémente la variable write à chaque fois que la fonction échange deux entiers
    """
    global write
    write += 1

def compare_array():
    """
    incrémente la variable compare à chaque fois que la fonction compare deux entiers
    """
    global compare
    compare += 1

def reset_counters():
    """Réinitialise les compteurs d'opérations"""
    global read, write, compare
    read = 0
    write = 0
    compare = 0