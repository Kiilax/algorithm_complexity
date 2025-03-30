import csv
import time
import random
from trirapide import trirapide, read, write, compare, reset_counters

def run_python_quick_sort(size):
    """
    Exécute le tri rapide Python avec un tableau de taille donnée
    et retourne les métriques de performance.
    """
    reset_counters()  # Réinitialise les compteurs
    arr = [random.randint(0, size) for _ in range(size)]  # Crée un tableau aléatoire
    
    start_time = time.time()
    trirapide(arr, 0, len(arr) - 1)  # Appel du tri rapide
    end_time = time.time()
    
    elapsed_time = end_time - start_time
    
    return size, elapsed_time, read, write, compare

def write_results_to_csv(results, filename="python/mesures_py.csv"):
    """
    Écrit les résultats dans un fichier CSV.
    """
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["N°", "Size", "Time (s)", "Reads", "Writes", "Compares"])
        writer.writerows(results)

def main():
    """
    Fonction principale qui exécute les tests de performance.
    """
    num_tests = 53
    results = []
    size = 100  # Taille initiale du tableau

    for i in range(num_tests):
        print(f"Running test {i + 1} with size {size}")
        result = run_python_quick_sort(size)
        results.append([i + 1] + list(result))
        size = int(size * 1.2)  # Augmente la taille de 20% à chaque itération

    write_results_to_csv(results)
    print("Results written to python/python_results.csv")

if __name__ == "__main__":
    main()