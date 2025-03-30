#include "insertionSort.h"

size_t readCount = 0;
size_t writeCount = 0;
size_t compareCount = 0;

void insertionSort(size_t *array, size_t size)
{
    size_t i, j, key;

    for (i = 1; i < size; i++)
    {
        j = i - 1;
        key = readArray(array, i);

        while (j != (size_t)-1 && compare(key, readArray(array, j)))
        {
            writeArray(array, readArray(array, j), j + 1);
            j--;
        }
        writeArray(array, key, j + 1);
    }
}

size_t readArray(size_t *array, size_t index)
{
    readCount++;

    return array[index];
}

void writeArray(size_t *array, size_t value, size_t index)
{
    writeCount++;

    array[index] = value;
}

bool compare(size_t lowestValue, size_t highestValue)
{
    compareCount++;

    return lowestValue < highestValue;
}

void resetCounters()
{
    readCount = 0;
    writeCount = 0;
    compareCount = 0;
}

int main(int argc, char *argv[])
{
    size_t taille = 10;

    for (int i = 0; i < 10; i++)
    {
        size_t *tab = malloc(taille * sizeof(size_t));

        for (size_t i = 0; i < taille; i++)
        {
            tab[i] = rand() % 100;
            // printf("%ld ", tab[i]);
        }
        // printf("\n");

        insertionSort(tab, taille);
        printf("Tri d'un tableau de taille %ld...\n\n", taille);

        // for (size_t i = 0; i < taille; i++)
        // {
        //     printf("%ld ", tab[i]);
        // }
        // printf("\n");

        printf("Compteur de lecture : %ld\n", readCount);
        printf("Compteur d'écriture : %ld\n", writeCount);
        printf("Compteur de comparaison : %ld\n\n", compareCount);

        free(tab);

        resetCounters();
        taille += 10;
    }

    return 0;
}