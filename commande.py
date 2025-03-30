import pandas as pd
import matplotlib.pyplot as plt

def save_and_plot_execution_times():
    try:
        # Charger les données des fichiers CSV
        cs_data = pd.read_csv('./C#/mesures_cs.csv')
        java_data = pd.read_csv('./java/mesures_java.csv')
        python_data = pd.read_csv('./python/mesures_py.csv')

        # Vérifier que les colonnes nécessaires existent
        if 'Size' not in cs_data.columns or 'Time (s)' not in cs_data.columns:
            raise ValueError("Les colonnes 'Size' ou 'Time (s)' sont absentes de mesures_cs.csv")
        if 'Size' not in java_data.columns or 'Time (s)' not in java_data.columns:
            raise ValueError("Les colonnes 'Size' ou 'Time (s)' sont absentes de mesures_java.csv")

        # Extraire les tailles des tableaux et les temps d'exécution
        sizes = cs_data['Size']
        cs_times = cs_data['Time (s)']
        java_times = java_data['Time (s)']

        # Limiter les données de Python aux 20 premières valeurs
        python_data_limited = python_data.head(36)
        python_sizes = python_data_limited['Size']
        python_times = python_data_limited['Time (s)']

        # Vérifier que les tailles sont dans la plage attendue
        if sizes.min() < 10 or sizes.max() > 2346801:
            raise ValueError("Les tailles des tableaux dans mesures_cs.csv sont hors de la plage attendue (10 à 2346801)")

        # Créer un DataFrame pour enregistrer les résultats
        result_data = pd.DataFrame({
            'Taille': sizes,
            'C# (s)': cs_times,
            'Java (s)': java_times,
            'Python (s)': python_times
        })

        # Enregistrer le DataFrame dans un fichier CSV
        result_data.to_csv('execution_times_comparison.csv', index=False)
        print("Les temps d'exécution ont été enregistrés dans 'execution_times_comparison.csv'.")

        # Générer le graphique
        plt.figure(figsize=(15, 6))
        plt.plot(result_data['Taille'], result_data['C# (s)'], label='C#', marker='o')  # Utiliser 'o' pour les cercles
        plt.plot(result_data['Taille'], result_data['Java (s)'], label='Java', marker='^')  # Utiliser '^' pour les triangles
        plt.plot(python_sizes, python_times, label='Python', marker='s')  # Utiliser 's' pour les carrés

        # Ajouter des labels, une légende et une grille
        plt.xlabel('Taille du tableau')
        plt.ylabel('Temps (s)')
        plt.title('Comparaison de l\'efficacité des langages en fonction de la taille des tableaux')
        plt.legend()
        plt.grid(True)

        # Utiliser une échelle logarithmique pour l'axe des x
        plt.xscale('log')

        # Sauvegarder le graphique
        plt.tight_layout()
        plt.savefig('efficiency_comparison.png')
        print("Le graphique a été enregistré sous le nom 'efficiency_comparison.png'.")

    except Exception as e:
        print(f"Erreur lors de l'enregistrement ou de la génération du graphique: {e}")

# Enregistrer les temps d'exécution et générer le graphique
save_and_plot_execution_times()
