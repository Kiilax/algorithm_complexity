#include "headers/algos.h"
#include "headers/std.h"

void export_to_csv(char *algo_name, char *order_name, size_t size, OperationCounts *counter)
{
    char filename[100];
    snprintf(filename, sizeof(filename), "../mesures/complexity/%s_operations_%s.csv", algo_name, order_name);

    // Check if file exists to determine if we need to write headers
    bool file_exists = access(filename, F_OK) == 0;

    FILE *file = fopen(filename, "a");
    if (file == NULL)
    {
        perror("Erreur lors de l'ouverture du fichier");
        return;
    }

    // Write headers if file didn't exist
    if (!file_exists)
    {
        fprintf(file, "Size,Reads,Writes,Compares\n");
    }

    fprintf(file, "%zu,%zu,%zu,%zu\n", size, counter->readCount, counter->writeCount, counter->compareCount);
    fclose(file);
}

void process_algorithm(char *algo_name, char *order_name, size_t size, OperationCounts *counter)
{
    size_t *array = malloc(size * sizeof(size_t));
    if (array == NULL)
    {
        perror("Erreur lors de l'allocation de mémoire");
        return;
    }

    generate_array(array, size, order_name);

    if (strcmp(algo_name, "quickSort") == 0)
    {
        quick_sort_count(array, size, counter);
    }
    else if (strcmp(algo_name, "insertionSort") == 0)
    {
        insertion_sort_count(array, size, counter);
    }
    else if (strcmp(algo_name, "mergeSort") == 0)
    {
        merge_sort_count(array, size, counter);
    }
    else
    {
        fprintf(stderr, "Algorithme inconnu: %s\n", algo_name);
        free(array);
        return;
    }

    export_to_csv(algo_name, order_name, size, counter);
    resetCounters(counter);

    // print in green background
    printf("\033[1;32m%s sort with %s order [%ld] successful!\033[0m\n", algo_name, order_name, size);
    free(array);
}

int main()
{
    srand(time(NULL));
    OperationCounts counter;
    char *algo_name[] = {"quickSort", "insertionSort", "mergeSort"};
    char *order_name = "random";

    for (size_t size = 100; size <= 1000; size += 50)
    {
        for (size_t i = 0; i < sizeof(algo_name) / sizeof(algo_name[0]); i++)
        {
            process_algorithm(algo_name[i], order_name, size, &counter);
        }
    }

    return 0;
}