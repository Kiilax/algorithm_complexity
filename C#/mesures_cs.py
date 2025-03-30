import subprocess
import csv
import random
import os

MAX_ARRAY_SIZE = 1000000

def compile_csharp():
    """Compile le programme C#"""
    try:
        subprocess.run(["mcs", "-out:trirapide.exe", "trirapide.cs"], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Erreur de compilation: {e.stderr}")
        return False

def run_test(array):
    """Exécute un test avec un tableau spécifique"""
    try:
        input_data = ' '.join(map(str, array))
        result = subprocess.run(
            ["mono", "./trirapide.exe"],
            input=input_data,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip().split(',')
    except subprocess.CalledProcessError as e:
        print(f"Erreur d'exécution: {e.stderr}")
        return None

def generate_array(size, scenario="random"):
    """Génère un tableau selon différents scénarios"""
    size = min(size, MAX_ARRAY_SIZE)  # Ne pas dépasser la taille max
    if scenario == "random":
        return [random.randint(0, size) for _ in range(size)]
    elif scenario == "sorted":
        return list(range(size))
    elif scenario == "reverse_sorted":
        return list(range(size, 0, -1))
    elif scenario == "almost_sorted":
        arr = list(range(size))
        for _ in range(max(1, size // 10)):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    else:
        raise ValueError("Scénario inconnu")

def main():
    if not os.path.exists("trirapide.cs"):
        print("Fichier trirapide.cs introuvable")
        return

    if not compile_csharp():
        return

    scenarios = ["random", "sorted", "reverse_sorted", "almost_sorted"]
    results = []
    size = 100

    scenario = "random"

    for i in range(53):
        arr = generate_array(size, scenario)
        print(f"Test {i+1} - Scénario: {scenario} - Taille: {size}")
        metrics = run_test(arr)

        if metrics and len(metrics) == 5: 
            results.append([i + 1, size] + [float(x) if '.' in x else int(x) for x in metrics[1:]])
            size = int(size * 1.2)
        else:
            print(f"Erreur dans les métriques retournées: {metrics}")
            break

    # Sauvegarde des résultats
    with open("mesures_cs.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["N°", "Size", "Time (s)", "Reads", "Writes", "Compares"])
        writer.writerows(results)

    print("Résultats sauvegardés dans mesures_cs.csv")

if __name__ == "__main__":
    main()
