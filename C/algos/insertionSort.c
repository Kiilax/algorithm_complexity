#include "insertionSort.h"

void insertionSort(size_t *array, size_t size)
{
    size_t i, j, key;

    for (i = 1; i < size; i++)
    {
        j = i - 1;
        key = array[i];

        while (j != (size_t)-1 && key < array[j])
        {
            array[j + 1] = array[j];
            j--;
        }
        array[j + 1] = key;
    }
}

int main(int argc, char *argv[])
{
    size_t taille = 5;
    size_t *tab = malloc(taille * sizeof(size_t));

    for (size_t i = 0; i < taille; i++)
    {
        tab[i] = rand() % 100;
        printf("%ld ", tab[i]);
    }
    printf("\n");

    insertionSort(tab, taille);

    for (size_t i = 0; i < taille; i++)
    {
        printf("%ld ", tab[i]);
    }
    printf("\n");

    free(tab);
    return 0;
}