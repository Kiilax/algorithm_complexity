#include "quickSort.h"
#include <time.h>

void quickSort(size_t *array, size_t firstIndex, size_t lastIndex)
{
    if (firstIndex < lastIndex)
    {
        size_t pivot = partition(array, firstIndex, lastIndex);
        quickSort(array, firstIndex, pivot);
        quickSort(array, pivot + 1, lastIndex);
    }
}

size_t partition(size_t *array, size_t firstIndex, size_t lastIndex)
{
    size_t pivot = array[lastIndex - 1];
    size_t i = firstIndex;

    for (size_t j = firstIndex; j < lastIndex - 1; j++)
    {
        if (array[j] <= pivot)
        {
            size_t temp = array[i];
            array[i] = array[j];
            array[j] = temp;
            i++;
        }
    }

    size_t temp = array[i];
    array[i] = array[lastIndex - 1];
    array[lastIndex - 1] = temp;

    return i;
}

int main(int argc, char *argv[])
{
    size_t taille = 100000;
    size_t *tab = malloc(taille * sizeof(size_t));

    srand(time(NULL));

    for (size_t i = 0; i < taille; i++)
    {
        tab[i] = rand() % 100;
        // printf("%ld ", tab[i]);
    }
    // printf("\n");
    printf("Array of Size %ld created.\n", taille);

    // count how much time it takes to sort the array
    clock_t begin = clock();
    quickSort(tab, 0, taille);
    clock_t end = clock();
    double time_spent = (double)(end - begin) / CLOCKS_PER_SEC;
    printf("Time spent: %f\n", time_spent);

    // for (size_t i = 0; i < taille; i++)
    // {
    //     printf("%ld ", tab[i]);
    // }
    // printf("\n");

    free(tab);
    return 0;
}