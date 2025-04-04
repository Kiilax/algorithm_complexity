compare_languages_barplot <- function(algo, languages = c("java", "python", "c"), array_size = 89570) {
  # Load required packages
  library(ggplot2)
  library(dplyr)
  library(patchwork)

  # Map algorithm codes to full names
  algos <- c("i" = "Insertion Sort", 
             "m" = "Merge Sort", 
             "q" = "Quick Sort")
  
  # Validate algorithm parameter
  if (!algo %in% names(algos)) {
    stop("Invalid algorithm. Please use 'i', 'm', or 'q'.")
  }
  
  # Create an empty data frame to store all data
  all_data <- data.frame()
  
  # Read data files for each language
  for (lang in languages) {
    tryCatch({
      # Read data for the current language and algorithm
      algo_data <- read.csv(paste0("./mesures/", lang, "/", algo, ".csv")) %>% 
        filter(size == array_size) %>%  # Filter for the specific array size
        mutate(Language = lang, Algorithm = algos[algo]) %>%
        select(Language, Algorithm, time, memory)
      
      all_data <- bind_rows(all_data, algo_data)
    }, error = function(e) {
      message(paste("Warning: Could not load data for language", lang, "-", e$message))
    })
  }
  
  # Check if we have any data
  if (nrow(all_data) == 0) {
    stop("No data available for any of the specified languages with array size ", array_size)
  }
  
  # Define color palette for languages
  language_colors <- c("java" = "#E69F00", 
                      "python" = "#56B4E9", 
                      "c" = "#009E73",
                      "typescript" = "#CC79A7",
                      "csharp" = "#D55E00",
                      "rust" = "#0072B2")
  
  # Filter to only include colors for languages we actually have data for
  available_langs <- unique(all_data$Language)
  language_colors <- language_colors[names(language_colors) %in% available_langs]
  
  # Get algorithm name for titles
  algo_name <- algos[algo]
  
  # Create time comparison plot
  time_plot <- ggplot(all_data, aes(x = Language, y = time, fill = Language)) +
    geom_bar(stat = "identity", position = "dodge", width = 0.7) +
    scale_fill_manual(values = language_colors) +
    labs(title = paste(algo_name, "Time Comparison"),
         subtitle = paste("Array Size =", format(array_size, big.mark = ",")),
         x = "Programming Language",
         y = "Time (seconds)") +
    theme_minimal(base_size = 12) +
    theme(legend.position = "none",
          plot.title = element_text(face = "bold"),
          axis.text.x = element_text(angle = 45, hjust = 1))
  
  # Create memory comparison plot
  memory_plot <- ggplot(all_data, aes(x = Language, y = memory, fill = Language)) +
    geom_bar(stat = "identity", position = "dodge", width = 0.7) +
    scale_fill_manual(values = language_colors) +
    labs(title = paste(algo_name, "Memory Comparison"),
         subtitle = paste("Array Size =", format(array_size, big.mark = ",")),
         x = "Programming Language",
         y = "Memory (KB)") +
    theme_minimal(base_size = 12) +
    theme(legend.position = "none",
          plot.title = element_text(face = "bold"),
          axis.text.x = element_text(angle = 45, hjust = 1))
  
  # Combine plots side by side
  combined_plot <- (time_plot + memory_plot) + 
    plot_layout(ncol = 2) +
    plot_annotation(
      title = paste("Performance Comparison:", algo_name),
      theme = theme(plot.title = element_text(size = 14, face = "bold", hjust = 0.5))
    )
  
  # Create output directory if it doesn't exist
  if (!dir.exists("./graphs/complexite")) {
    dir.create("./graphs/complexite", recursive = TRUE)
  }
  
  # Save the plot
  output_file <- paste0("./graphs/complexite/", algo, "_sort_comparison_", array_size, ".png")
  ggsave(output_file, combined_plot, 
         width = 12, 
         height = 6, 
         dpi = 300,
         bg = "white")
  
  print(paste("Comparison plot saved to:", output_file))
  
  return(combined_plot)
}

# Example usage:
compare_languages_barplot("i", c("java", "typescript", "c", "csharp"), 89570)
compare_languages_barplot("q", c("java", "typescript", "c", "csharp"), 999992)
compare_languages_barplot("m", c("java", "typescript", "c", "csharp"), 999992)