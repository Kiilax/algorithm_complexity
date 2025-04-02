
if (!require(ggplot2)) install.packages("ggplot2")
if (!require(gridExtra)) install.packages("gridExtra")
if (!require(dplyr)) install.packages("dplyr")
if (!require(patchwork)) install.packages("patchwork")

library(ggplot2)
library(gridExtra)
library(patchwork)
library(dplyr)
  
generate_combined_plot <- function() {
  # Load all three datasets
  quick_data <- read.csv("./mesures/complexity/quickSort_operations_random.csv")
  merge_data <- read.csv("./mesures/complexity/mergeSort_operations_random.csv")
  insertion_data <- read.csv("./mesures/complexity/insertionSort_operations_random.csv")
  
  # Add algorithm identifier to each dataset
  quick_data$Algorithm <- "QuickSort"
  merge_data$Algorithm <- "MergeSort"
  insertion_data$Algorithm <- "InsertionSort"
  
  # Combine all data
  combined_data <- rbind(quick_data, merge_data, insertion_data)
  
  # Calculate total operations
  combined_data$Total <- combined_data$Reads + combined_data$Writes + combined_data$Compares
  
  # Create color palette
  algo_colors <- c("QuickSort" = "#E69F00", 
                   "MergeSort" = "#56B4E9", 
                   "InsertionSort" = "#009E73")
  
  # Common theme settings
  common_theme <- function() {
    theme_minimal() +
    theme(legend.position = "bottom",
          plot.title = element_text(size = 10),
          axis.title = element_text(size = 8))
  }
  
  # Plot 1: Comparison of Reads
  p1 <- ggplot(combined_data, aes(x = Size, y = Reads, color = Algorithm)) +
    geom_smooth(linewidth = 1, se = FALSE) +
    scale_color_manual(values = algo_colors) +
    labs(title = "Read Operations Comparison",
         x = "Array Size",
         y = "Read Count") +
    common_theme()
  
  # Plot 2: Comparison of Writes
  p2 <- ggplot(combined_data, aes(x = Size, y = Writes, color = Algorithm)) +
    geom_smooth(linewidth = 1, se = FALSE) +
    scale_color_manual(values = algo_colors) +
    labs(title = "Write Operations Comparison",
         x = "Array Size",
         y = "Write Count") +
    common_theme()
  
  # Plot 3: Comparison of Compares
  p3 <- ggplot(combined_data, aes(x = Size, y = Compares, color = Algorithm)) +
    geom_smooth(linewidth = 1, se = FALSE) +
    scale_color_manual(values = algo_colors) +
    labs(title = "Comparison Operations Comparison",
         x = "Array Size",
         y = "Compare Count") +
    common_theme()
  
  # Plot 4: Total operations comparison
  p4 <- ggplot(combined_data, aes(x = Size, y = Total, color = Algorithm)) +
    geom_smooth(linewidth = 1.5, se = FALSE) +
    scale_color_manual(values = algo_colors) +
    labs(title = "Total Operations (Reads + Writes + Compares)",
         x = "Array Size",
         y = "Total Operations") +
    theme_minimal() +
    theme(legend.position = "bottom",
          plot.title = element_text(size = 12))
  
  # Combine plots using patchwork
  top_row <- (p1 + p2 + p3) + plot_layout(nrow = 1)
  combined_plot <- top_row / p4 + plot_layout(heights = c(1, 1.5))
  
  # Save the combined plot
  ggsave("graphs/combined_operations_analysis.pdf", combined_plot, 
         width = 12, height = 9)
  
  print("Combined plot generated successfully!")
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
  plot <- ggplot(data, aes(x = Size)) +
    geom_smooth(aes(y = Reads, color = "Lecture"), linewidth = 1) +
    geom_smooth(aes(y = Writes, color = "Écriture"), linewidth = 1) +
    geom_smooth(aes(y = Compares, color = "Comparaison"), linewidth = 1) +
    labs(title = title,
         x = "Taille du tableau",
         y = "Nombre d'opérations",
         color = "Type d'opération") +
    theme_minimal()

  # Sauvegarder le graphique en PDF
  ggsave(output_pdf, plot, width = 8, height = 6)
}

generate_performance_plots <- function(lang) {
  # Load required packages

  
  library(ggplot2)
  library(dplyr)
  library(patchwork)
  
  # Read data files
  insertion <- read.csv(paste0("./mesures/",lang,"/i.csv")) %>% mutate(Algorithm = "Insertion Sort")
  merge <- read.csv(paste0("./mesures/",lang,"/m.csv")) %>% mutate(Algorithm = "Merge Sort")
  quick <- read.csv(paste0("./mesures/",lang,"/q.csv")) %>% mutate(Algorithm = "Quick Sort")
  
  # Combine all data
  all_data <- bind_rows(insertion, merge, quick)
  
  # Define color palette for order types
  order_colors <- c("sorted" = "#1f77b4", 
                   "random" = "#ff7f0e", 
                   "reverse" = "#2ca02c",
                   "constant" = "#d62728")
  
  # Create a list to store plots
  plot_list <- list()
  
  # Generate plots for each algorithm
  for (algo in c("Insertion Sort", "Merge Sort", "Quick Sort")) {
    algo_data <- all_data %>% filter(Algorithm == algo)
    
    # Time plot
    time_plot <- ggplot(algo_data, aes(x = size, y = time, color = order)) +
      geom_point(size = 2, alpha = 0.7) +
      geom_smooth(se = FALSE, method = "loess", linewidth = 1) +
      scale_color_manual(values = order_colors) +
      labs(title = paste(algo, "Time Performance"),
           x = "Array Size",
           y = "Time (seconds)",
           color = "Order Type") +
      theme_minimal() +
      theme(legend.position = "bottom",
            plot.title = element_text(size = 10))
    
    # Memory plot
    memory_plot <- ggplot(algo_data, aes(x = size, y = memory, color = order)) +
      geom_point(size = 2, alpha = 0.7) +
      geom_smooth(se = FALSE, method = "loess", linewidth = 1) +
      scale_color_manual(values = order_colors) +
      labs(title = paste(algo, "Memory Usage"),
           x = "Array Size",
           y = "Memory (KB)",
           color = "Order Type") +
      theme_minimal() +
      theme(legend.position = "bottom",
            plot.title = element_text(size = 10))
    
    # Combine time and memory plots
    plot_list[[algo]] <- time_plot + memory_plot + plot_layout(ncol = 2)
  }
  
  # Combine all plots vertically
  final_plot <- wrap_plots(plot_list, nrow = 3) + 
    plot_layout(guides = "collect") &
    theme(legend.position = "bottom")
  
  # Save the plot
  ggsave(paste0("performance_comparison_", lang, ".png"), final_plot, 
       width = 12, height = 15, dpi = 600)
  
  print("Performance comparison plot generated successfully!")
}

compare_t_and_q <- function() {
  # Load required packages
  if (!require(ggplot2)) install.packages("ggplot2")
  if (!require(dplyr)) install.packages("dplyr")
  if (!require(patchwork)) install.packages("patchwork")
  
  library(ggplot2)
  library(dplyr)
  library(patchwork)
  
  # Read data files
  t_data <- read.csv("./mesures/c/s.csv") %>% mutate(Algorithm = "QuickSort (s)")
  q_data <- read.csv("./mesures/c/q.csv") %>% mutate(Algorithm = "QuickSort3Ways (q)")
  
  # Combine the data
  combined_data <- bind_rows(t_data, q_data)
  
  # Define color palette
  algo_colors <- c("QuickSort3Ways (t)" = "#E69F00", 
                   "QuickSort (q)" = "#56B4E9")
  
  # Create comparison plots
  time_plot <- ggplot(combined_data, aes(x = size, y = time, color = Algorithm)) +
    geom_point(size = 2, alpha = 0.7) +
    geom_smooth(se = FALSE, method = "loess", linewidth = 1) +
    scale_color_manual(values = algo_colors) +
    labs(title = "Time Performance Comparison",
         x = "Array Size",
         y = "Time (seconds)",
         color = "Algorithm") +
    facet_wrap(~order, scales = "free_y") +
    theme_minimal() +
    theme(legend.position = "bottom")
  
  memory_plot <- ggplot(combined_data, aes(x = size, y = memory, color = Algorithm)) +
    geom_point(size = 2, alpha = 0.7) +
    geom_smooth(se = FALSE, method = "loess", linewidth = 1) +
    scale_color_manual(values = algo_colors) +
    labs(title = "Memory Usage Comparison",
         x = "Array Size",
         y = "Memory (KB)",
         color = "Algorithm") +
    facet_wrap(~order, scales = "free_y") +
    theme_minimal() +
    theme(legend.position = "bottom")
  
  # Combine plots vertically
  combined_plot <- time_plot / memory_plot + 
    plot_layout(heights = c(1, 1)) &
    theme(legend.position = "bottom")
  
  # Save the plot
  ggsave("comparison_t_vs_q.png", combined_plot, 
         width = 10, height = 10, dpi = 300)
  
  print("Comparison plot between t.csv and q.csv generated successfully!")
}

# Run the function
# compare_t_and_q()

# Run the function

# Générer les graphiques pour les trois types de tableaux
# generate_plot("./mesures/complexity/quickSort_operations_random.csv", "Nb d'opérations du tri par quick (tableaux constants)", "graphs/quickSort_operations_random.pdf")
# generate_plot("./mesures/complexity/mergeSort_operations_random.csv", "Nb d'opérations du tri par merge (tableaux constants)", "graphs/mergeSort_operations_random.pdf")
# generate_plot("./mesures/complexity/insertionSort_operations_random.csv", "Nb d'opérations du tri par insertion (tableaux constants)", "graphs/insertionSort_operations_random.pdf")

# Generate the combined plot
generate_combined_plot()
langs <- c("c", "typescript")
for (lang in langs) {
  generate_performance_plots(lang)
}