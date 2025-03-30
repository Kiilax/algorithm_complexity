#include "headers/algos.h"
#include "headers/std.h"

bool test_algo(const char *algo, const char *order, size_t size)
{
    size_t *tab = malloc(size * sizeof(size_t));
    generate_array(tab, size, order);

    if (strcmp(algo, "i") == 0)
        insertion_sort(tab, size);
    else if (strcmp(algo, "q") == 0)
        quick_sort(tab, size);
    else if (strcmp(algo, "m") == 0)
        merge_sort(tab, size);
    else
    {
        printf("Unknown algorithm: %s\n", algo);
        free(tab);
        return false;
    }

    // Verify if the array is sorted
    for (size_t i = 0; i < size - 1; i++)
    {
        if (tab[i] > tab[i + 1])
        {
            // print in red background
            printf("\033[1;31m%s sort failed!\033[0m\n", algo);
            free(tab);
            return false;
        }
    }

    // Print success message in green
    printf("\033[1;32m%s sort successful!\033[0m\n", algo);

    free(tab);
    return true;
}

int main()
{
    const char *algorithms[] = {"i", "q", "m"};
    for (size_t i = 0; i < sizeof(algorithms) / sizeof(algorithms[0]); i++)
    {
        test_algo(algorithms[i], "random", 1000);
    }
    return 0;
}
