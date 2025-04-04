library(ggplot2)
library(dplyr)
library(patchwork)

# Define consistent colors for algorithms
algo_colors <- c(
  "Basic QuickSort" = "#E41A1C",  # Red
  "Shuffle QuickSort" = "#377EB8",  # Blue
  "3-Way QuickSort" = "#4DAF4A"  # Green
)

# Read and combine data
all_data <- rbind(
  read.csv("./mesures/hypothese/b.csv") %>% mutate(algorithm = "Basic QuickSort"),
  read.csv("./mesures/hypothese/s.csv") %>% mutate(algorithm = "Shuffle QuickSort"),
  read.csv("./mesures/hypothese/w.csv") %>% mutate(algorithm = "3-Way QuickSort")
) %>%
  mutate(
    order = factor(order, levels = c("random", "sorted", "reverse", "constant")),
    algorithm = factor(algorithm, levels = names(algo_colors))
  )

# Create plotting function for each input type
create_order_plot <- function(input_type) {
  ggplot(filter(all_data, order == input_type), 
         aes(x = size, y = time, color = algorithm)) +
    geom_point(size = 1.5, alpha = 0.4) +
    geom_smooth(se = FALSE, method = "loess", linewidth = 1.2) +
    scale_color_manual(values = algo_colors) +
    labs(
      title = paste("Input Type:", toupper(input_type)),
      x = "Array Size",
      y = "Time (seconds)",
      color = "Algorithm"
    ) +
    theme_minimal() +
    theme(
      legend.position = "bottom",
      plot.title = element_text(size = 12, face = "bold", hjust = 0.5),
      panel.background = element_rect(fill = "white"),
      plot.background = element_rect(fill = "white")
    ) +
    scale_x_continuous(labels = scales::comma) +
    scale_y_continuous(labels = scales::comma)
}

# Generate all four plots
order_plots <- lapply(levels(all_data$order), create_order_plot)

# Combine into 2x2 grid
combined_plot <- wrap_plots(order_plots, ncol = 2) +
  plot_annotation(
    title = "QuickSort Algorithms Performance",
    theme = theme(plot.title = element_text(hjust = 0.5, size = 14, face = "bold"))
  )

# Save outputs
ggsave("./graphs/hypothese/quicksort_algorithms_performance.png", combined_plot, 
    width = 10, height = 8, dpi = 300, bg = "white", create.dir = TRUE)

# Save individual plots
for (i in seq_along(order_plots)) {
  ggsave(
    paste0("./graphs/hypothese/quicksort_", levels(all_data$order)[i], "_comparison.png"), 
    order_plots[[i]], 
    width = 6, height = 5, dpi = 300, bg = "white", create.dir = TRUE
  )
}