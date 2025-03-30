# Définir le chemin de la bibliothèque utilisateur
.libPaths("~/R/library")

# Installer ggplot2 si nécessaire
if (!require(ggplot2)) {
  install.packages("ggplot2", dependencies = TRUE, lib="~/R/library")
  library(ggplot2)
} else {
  library(ggplot2)
}

# Fonction pour générer et sauvegarder un graphique des temps d'exécution
generate_time_plot <- function(filename, title, output_pdf) {
  # Lire les données CSV
  data <- read.csv(filename)

  # Vérifier que les données sont bien chargées
  if (nrow(data) == 0) {
    stop(paste("Erreur : Le fichier", filename, "est vide ou mal formaté."))
  }

  # Création du graphique
  plot <- ggplot(data, aes(x = Taille, y = TimeElapsed)) +
    geom_line(color = "blue", linewidth = 1) +
    labs(title = title,
         x = "Taille du tableau",
         y = "Temps d'exécution (s)") +
    theme_minimal()

  # Sauvegarder le graphique en PDF
  ggsave(output_pdf, plot, width = 8, height = 6)
}

# Générer les graphiques des temps d'exécution
generate_time_plot("data/insertionSort_time_uniform.csv", "Temps d'exécution du tri par insertion (tableaux aléatoires)", "graphs/insertionSort_time_uniform.pdf")
generate_time_plot("data/insertionSort_time_sorted.csv", "Temps d'exécution du tri par insertion (tableaux triés)", "graphs/insertionSort_time_sorted.pdf")
generate_time_plot("data/insertionSort_time_constant.csv", "Temps d'exécution du tri par insertion (tableaux constants)", "graphs/insertionSort_time_constant.pdf")

print("Graphiques des temps d'exécution générés avec succès !")
