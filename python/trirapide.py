# tri rapide

def partitionner(T, premier, dernier,  pivot):
    T[pivot], T[dernier] = T[dernier], T[pivot] # On place le pivot en dernière position
    j = premier # On initialise l'indice de la première valeur plus grande que le pivot
    for i in range(premier, dernier): # On parcourt le tableau
        if T[i] <= T[dernier]: # Si la valeur est plus petite que le pivot
            T[i], T[j] = T[j], T[i] # On la place à gauche du pivot
            j += 1 # On incrémente l'indice de la première valeur plus grande que le pivot
    T[j], T[dernier] = T[dernier], T[j] # On replace le pivot à sa place
    return j # on retourne l'indice du pivot
    


def trirapide(T, premier, dernier):
    """
    Tri rapide d'un tableau d'entiers
    :param tab: tableau d'entiers
    """
    assert type(T) == list, "Le tableau doit être une liste"
    assert type(premier) == int, "L'indice du premier élément doit être un entier"
    assert type(dernier) == int, "L'indice du dernier élément doit être un entier"
    
    if premier < dernier :
        pivot = partitionner(T, premier, dernier, premier)
        trirapide(T, premier, pivot-1)
        trirapide(T, pivot+1, dernier)


# Main
if __name__ == "__main__":
    tab = [3, 6, 8, 10, 1, 2, 1]
    print(trirapide(tab))
