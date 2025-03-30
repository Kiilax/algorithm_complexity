#!/usr/bin/python3
import subprocess
import random
import csv
import os
from pathlib import Path


orders = ['sorted','random', 'reverse']

def time_command(command):
    """
    Function to measure execution time and memory consumption
    :param command: command to execute
    :return: tuple (user_time, memory_kb)
    """
    result = subprocess.run(
        f"/usr/bin/time -f'%U %M' {command}", 
        shell=True, 
        stdout=subprocess.PIPE, 
        stderr=subprocess.PIPE
    )
    res = result.stderr.decode("utf-8").strip()
    time_str, mem_str = res.split()
    return float(time_str), int(mem_str)

def generate_test_cases(algo):
    """Generate test cases with different sizes based on algorithm"""
    
    if algo == 'i':  # Insertion sort
        # 20 values between 1,000 and 100,000
        sizes = [int(x) for x in range(1000, 100001, (100000-1000)//19)]
    else:  # Merge and Quick sort
        # 20 values between 100,000 and 1,000,000
        sizes = [int(x) for x in range(100000, 1000001, (1000000-100000)//19)]
    
    return sizes

def run_tests(algo):
    """
    Run tests for a specific algorithm and save results to CSV
    :param algo: algorithm to test (i, m, q for insertion, merge, quick)
    """
    sizes = generate_test_cases(algo)
    output_dir = Path("mesures/c")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    csv_file = output_dir / f"{algo}.csv"
    with open(csv_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['size', 'order', 'time', 'memory'])
        
        for order in orders:
            for size in sizes:
                command = f"./C/bin/main {algo} {order} {size}"
                print(f"Running: {command}")
                
                try:
                    time, memory = time_command(command)
                    writer.writerow([size, order, time, memory])
                    f.flush()  # Ensure data is written after each test
                except Exception as e:
                    print(f"Error running {command}: {e}")

def main():
    algorithms = {
        'q': 'quick_sort',
        'm': 'merge_sort',
        'i': 'insertion_sort'
    }
    
    for algo_code, algo_name in algorithms.items():
        print(f"\nTesting {algo_name}...")
        run_tests(algo_code)

if __name__ == "__main__":
    main()