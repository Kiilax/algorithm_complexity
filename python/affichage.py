import matplotlib.pyplot as plt
import csv

def generate_graph():
    sizes = []
    times = []
    with open('mesures.csv', mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            sizes.append(int(row[0]))
            times.append(float(row[1]))

    plt.plot(sizes, times, marker='o')
    plt.title('Complexité du tri rapide')
    plt.xlabel('Taille du tableau')
    plt.ylabel('Temps (s)')
    plt.grid(True)
    plt.savefig('complexite_trirapide.png')
    # plt.show()  # Commented out to avoid warning

if __name__ == "__main__":
    generate_graph()