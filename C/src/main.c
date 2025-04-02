#include "headers/algos.h"
#include "headers/std.h"
int main(int argc, char *argv[])
{
    // ./bin/main <algo> <order> <size>
    // Example: ./bin/main i random 1000
    if (argc != 4)
    {
        fprintf(stderr, "Usage: %s <algo> <order> <size>\n", argv[0]);
        return 1;
    }
    char *algo = argv[1];
    char *order = argv[2];
    size_t size = atoi(argv[3]);

    size_t *array = malloc(size * sizeof(size_t));
    generate_array(array, size, order);

    switch (algo[0])
    {
    case 'i':
        insertion_sort(array, size);
        break;
    case 'q':
        quick_sort_3way(array, size);
        break;
    case 'm':
        merge_sort(array, size);
        break;
    case 'b':
        quick_sort(array, size);
        break;
    case 's':
        quick_sort_shuffle(array, size);
        break;
    case 'w':
        quick_sort_3way(array, size);
        break;
    }
    free(array);
    exit(0);
}