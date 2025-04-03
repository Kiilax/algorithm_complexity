def sousTriFusion(A, p, r):
    """
    Fonction récursive pour diviser le tableau et appeler la fusion.
    :param A: Tableau à trier
    :param p: Indice de début
    :param r: Indice de fin
    """
    if r - p > 1:  # Cas de base : un seul élément ou aucun
        q = (p + r) // 2
        sousTriFusion(A, p, q)
        sousTriFusion(A, q, r)
        fusion(A, p, q, r)

def fusion(A, p, q, r):
    """
    Fusionne deux sous-tableaux triés en un seul tableau trié.
    :param A: Tableau à fusionner
    :param p: Indice de début du premier sous-tableau
    :param q: Indice de fin du premier sous-tableau et début du second
    :param r: Indice de fin du second sous-tableau
    """
    gauche = A[p:q]
    droite = A[q:r]
    i = j = 0
    k = p

    while i < len(gauche) and j < len(droite):
        if gauche[i] <= droite[j]:
            A[k] = gauche[i]
            i += 1
        else:
            A[k] = droite[j]
            j += 1
        k += 1

    # Ajouter les éléments restants
    while i < len(gauche):
        A[k] = gauche[i]
        i += 1
        k += 1

    while j < len(droite):
        A[k] = droite[j]
        j += 1
        k += 1