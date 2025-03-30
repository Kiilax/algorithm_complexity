# Définir le chemin de la bibliothèque utilisateur
.libPaths("~/R/library")

# Installer ggplot2 si nécessaire
if (!require(ggplot2)) {
  install.packages("ggplot2", dependencies = TRUE, lib="~/R/library")
  library(ggplot2)
} else {
  library(ggplot2)
}

# Fonction pour générer et sauvegarder un graphique
generate_plot <- function(filename, title, output_pdf) {
  # Lire les données CSV
  data <- read.csv(filename)

  # Vérifier que les données sont bien chargées
  if (nrow(data) == 0) {
    stop(paste("Erreur : Le fichier", filename, "est vide ou mal formaté."))
  }

  # Création du graphique
  plot <- ggplot(data, aes(x = Taille)) +
    geom_line(aes(y = ReadCount, color = "Lecture"), linewidth = 1) +
    geom_line(aes(y = WriteCount, color = "Écriture"), linewidth = 1) +
    geom_line(aes(y = CompareCount, color = "Comparaison"), linewidth = 1) +
    labs(title = title,
         x = "Taille du tableau",
         y = "Nombre d'opérations",
         color = "Type d'opération") +
    theme_minimal()

  # Sauvegarder le graphique en PDF
  ggsave(output_pdf, plot, width = 8, height = 6)
}

# Générer les graphiques pour les trois types de tableaux
generate_plot("data/insertionSort_operations_uniform.csv", "Nb d'opérations du tri par insertion (tableaux aléatoires)", "graphs/insertionSort_operations_uniform.pdf")
generate_plot("data/insertionSort_operations_sorted.csv", "Nb d'opérations du tri par insertion (tableaux triés)", "graphs/insertionSort_operations_sorted.pdf")
generate_plot("data/insertionSort_operations_constant.csv", "Nb d'opérations du tri par insertion (tableaux constants)", "graphs/insertionSort_operations_constant.pdf")

# generate_plot("data/quickSort_uniform.csv", "Complexité du tri rapide (tableaux aléatoires)", "graphs/quickSort_uniform.pdf")
# generate_plot("data/quickSort_sorted.csv", "Complexité du tri rapide (tableaux triés)", "graphs/quickSort_sorted.pdf")
# generate_plot("data/quickSort_constant.csv", "Complexité du tri rapide (tableaux constants)", "graphs/quickSort_constant.pdf")

# generate_plot("data/mergeSort_uniform.csv", "Complexité du tri fusion (tableaux aléatoires)", "graphs/mergeSort_uniform.pdf")
# generate_plot("data/mergeSort_sorted.csv", "Complexité du tri fusion (tableaux triés)", "graphs/mergeSort_sorted.pdf")
# generate_plot("data/mergeSort_constant.csv", "Complexité du tri fusion (tableaux constants)", "graphs/mergeSort_constant.pdf")

print("Graphiques générés avec succès !")
