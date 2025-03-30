library(ggplot2)

theme_set(theme_minimal())

mesures <- read.csv("mesures.csv")

ggplot(mesures,aes(x = taille, y = time)) +
geom_point() + geom_smooth(method = "lm") +
scale_x_continuous(labels = ~ paste(.x/1e3,"k")) +
labs(
  title = "Mesure des temps d'exécution de la fonction recherche en python",
  subtitle = "Tailles aléatoires entre 1000 et 10000",
  x = "Taille du tableau (entiers)",
  y = "Temps d'exécution (s)"
)

ggsave("figs/mesures1.png", width = 6, height = 4, dpi = 300, bg = "white")