#!/usr/bin/python3
import subprocess
import csv
from pathlib import Path

orders = ['sorted','random', 'reverse','constant']

import timeit

def time_command(command):
    """
    Function to measure execution time and memory consumption
    :param command: command to execute
    :return: tuple (user_time, memory_kb)
    """
    # Mesurer le temps d'exécution
    start_time = timeit.default_timer()
    result = subprocess.run(
        command,
        shell=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    end_time = timeit.default_timer()
    user_time = end_time - start_time

    # Mesurer la consommation de mémoire (si possible)
    memory_kb = 0  # Vous devrez peut-être utiliser un outil spécifique pour mesurer la mémoire

    return user_time, memory_kb


def generate_test_cases(algo):
    """Generate test cases with different sizes based on algorithm"""
    
    if algo == 'i':  # Insertion sort
        sizes = [int(x) for x in range(1000, 100001, (100000-1000)//19)]
    else: 
        sizes = [int(x) for x in range(100000, 1000000, (1000000-100000)//19)]
    
    return sizes

def run_tests(algo, cmd, lang):
    """
    Run tests for a specific algorithm and save results to CSV
    :param algo: algorithm to test (i, m, q for insertion, merge, quick)
    """
    sizes = generate_test_cases(algo)
    output_dir = Path(f"mesures/{lang}")
    output_dir.mkdir(parents=True, exist_ok=True)  # Crée le répertoire s'il n'existe pas
    
    csv_file = output_dir / f"{algo}.csv"
    with open(csv_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['size', 'order', 'time', 'memory'])
        
        for order in orders:
            for size in sizes:
                command = f"{cmd} {algo} {order} {size}"
                print(f"Running: {command}")
                
                try:
                    time, memory = time_command(command)
                    # Formater le temps avec plus de précision (10 décimales)
                    formatted_time = f"{time:.10f}"
                    writer.writerow([size, order, formatted_time, memory])
                    f.flush() 
                except Exception as e:
                    print(f"Error running {command}: {e}")

def main():
    commands ={
        # "typescript" : "node ./typescript/src/index.js",
        # "c" : "./C/bin/main",
        "csharp" : "mono ./C#/bin/main.exe",
        "java" : "java -cp ./java/bin main",
        # "python" : "python3 ./python/main.py"
    }
    algorithms = {
        'm': 'merge_sort',
        # 'i': 'insertion_sort',
        # 'q': 'quick_sort',
        # 't': 'quick_sort3way',
    }
    
    for lang, cmd in commands.items():
        for algo, algo_name in algorithms.items():
            print(f"Running tests for {algo_name} in {lang}")
            run_tests(algo, cmd, lang)

if __name__ == "__main__":
    main()