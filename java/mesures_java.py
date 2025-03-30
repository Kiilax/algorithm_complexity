import subprocess
import csv
import time
import random

def run_java_quick_sort(size):
    """
    Exécute le programme Java de tri rapide avec un tableau de taille donnée.
    """
    start_time = time.time()
    result = subprocess.run(["java", "-cp", "java", "trirapide", str(size)], capture_output=True, text=True)
    end_time = time.time()

    if result.returncode != 0:
        print("Error running Java QuickSort.")
        return None

    output = result.stdout.splitlines()

    if not output:
        print("No output from Java program.")
        return None

    try:
        # Extract the last line and split it correctly
        metrics = output[-1].split(", ")
        reads = int(metrics[0].split(":")[1].strip())
        writes = int(metrics[1].split(":")[1].strip())
        compares = int(metrics[2].split(":")[1].strip())
    except (IndexError, ValueError) as e:
        print(f"Error parsing output: {e}")
        return None

    elapsed_time = end_time - start_time

    return size, elapsed_time, reads, writes, compares

def write_results_to_csv(results, filename="java/mesures_java.csv"):
    """
    Écrit les résultats dans un fichier CSV.
    """
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["N°", "Size", "Time (s)", "Reads", "Writes", "Compares"])
        writer.writerows(results)

def main():
    num_tests = 53
    results = []
    size = 100

    for i in range(num_tests):
        print(f"Running test {i + 1} with size {size}")
        result = run_java_quick_sort(size)

        if result is None:
            print("Error running test")
            break

        results.append([i + 1] + list(result))
        size = int(size * 1.2)

    write_results_to_csv(results)
    print("Results written to java_results.csv")

if __name__ == "__main__":
    main()
