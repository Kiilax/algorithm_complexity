import random

def quick_sort_3way(arr, low, high):
    """
    Implémente le tri rapide à trois voies avec un pivot aléatoire.
    :param arr: Liste à trier
    :param low: Indice de début
    :param high: Indice de fin
    """
    if low >= high:
        return

    # Choisir un pivot aléatoire
    pivot_index = random.randint(low, high)
    arr[low], arr[pivot_index] = arr[pivot_index], arr[low]  # Mettre le pivot au début
    pivot = arr[low]

    # Partitionnement à trois voies
    lt = low  # Indice pour les éléments < pivot
    gt = high  # Indice pour les éléments > pivot
    i = low + 1  # Indice pour parcourir le tableau

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            i += 1

    # Appels récursifs pour les sous-tableaux
    quick_sort_3way(arr, low, lt - 1)
    quick_sort_3way(arr, gt + 1, high)

# Exemple d'utilisation
if __name__ == "__main__":
    # Générer un tableau aléatoire
    size = 20
    arr = [random.randint(0, 100) for _ in range(size)]
    print("Tableau initial :", arr)

    # Trier le tableau
    quick_sort_3way(arr, 0, len(arr) - 1)
    print("Tableau trié :", arr)