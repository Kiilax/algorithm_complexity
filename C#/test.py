import subprocess
import random

def generate_test_array(size, scenario="random"):
    """Génère un tableau de test selon un scénario donné."""
    if scenario == "random":
        return [random.randint(0, size) for _ in range(size)]
    elif scenario == "sorted":
        return list(range(size))
    elif scenario == "reverse_sorted":
        return list(range(size, 0, -1))
    elif scenario == "constant":
        return [42] * size
    else:
        raise ValueError("Scénario inconnu")

def is_sorted(array):
    """Vérifie si un tableau est trié."""
    return all(array[i] <= array[i + 1] for i in range(len(array) - 1))

def test_csharp_algorithm(algo, scenario, size):
    """Teste un algorithme C# avec un tableau donné."""
    array = generate_test_array(size, scenario)
    input_data = " ".join(map(str, array))

    try:
        result = subprocess.run(
            ["mono", f"./{algo}.exe"],
            input=input_data,
            capture_output=True,
            text=True,
            check=True
        )
        output = result.stdout.strip()
        metrics = output.split(",")
        
        # Vérifie que les métriques sont valides
        if len(metrics) != 5:
            print(f"Erreur : sortie inattendue pour {algo} avec {scenario} (taille {size})")
            return False

        # Vérifie si le tableau est trié
        sorted_array = list(map(int, metrics[0].split()))
        if not is_sorted(sorted_array):
            print(f"Erreur : le tableau n'est pas trié pour {algo} avec {scenario} (taille {size})")
            return False

        print(f"Succès : {algo} a trié correctement le tableau ({scenario}, taille {size})")
        return True

    except subprocess.CalledProcessError as e:
        print(f"Erreur lors de l'exécution de {algo} : {e}")
        return False

def main():
    algorithms = ["trirapide", "triinsertion", "trifusion"]
    scenarios = ["random", "sorted", "reverse_sorted", "constant"]
    sizes = [10, 100, 1000]  # Tailles de test

    for algo in algorithms:
        for scenario in scenarios:
            for size in sizes:
                print(f"Test de {algo} avec {scenario} (taille {size})...")
                test_csharp_algorithm(algo, scenario, size)

if __name__ == "__main__":
    main()