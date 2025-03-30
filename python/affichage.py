import matplotlib.pyplot as plt
import csv

def generate_graph():
    sizes = []
    times = []
    with open('mesures_py.csv', mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Ignorer l'en-tête
        for row in reader:
            sizes.append(int(row[2]))  # Colonne "size"
            times.append(float(row[1]))  # Colonne "time"

    plt.scatter(sizes, times, c='blue', label='Temps d\'exécution')
    plt.title('Complexité du tri rapide')
    plt.xlabel('Taille du tableau')
    plt.ylabel('Temps (s)')
    plt.grid(True)
    plt.legend()
    plt.savefig('complexite_trirapide.png')  # Sauvegarder le graphique en PNG
    # plt.show()  # Afficher le graphique

if __name__ == "__main__":
    generate_graph()