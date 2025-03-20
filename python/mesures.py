import csv
import time
import random
from trirapide import trirapide

def measure_trirapide():
    size = 2
    num_tests = 40
    with open('mesures.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["test_number", "time", "size"])
        for test_number in range(1, num_tests + 1):
            arr = [random.randint(0, size) for _ in range(size)]
            print("test number", test_number)
            start_time = time.time()
            trirapide(arr, 0, len(arr) - 1)
            end_time = time.time()
            writer.writerow([test_number, end_time - start_time, size])
            size = round(size * 1.5)

if __name__ == "__main__":
    measure_trirapide()