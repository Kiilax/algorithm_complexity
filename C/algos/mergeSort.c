#include "mergeSort.h"

void mergeSort(size_t *tab, size_t firstIndex, size_t lastIndex)
{
    if (firstIndex >= lastIndex - 1)
        return;

    size_t middleIndex = (firstIndex + lastIndex) / 2;

    mergeSort(tab, firstIndex, middleIndex);
    mergeSort(tab, middleIndex, lastIndex);

    merge(tab, firstIndex, middleIndex, lastIndex);
}

void merge(size_t *tab, size_t firstIndex, size_t middleIndex, size_t lastIndex)
{
    size_t nbElementsL = middleIndex - firstIndex;
    size_t nbElementsR = lastIndex - middleIndex;

    size_t *tabL = malloc(nbElementsL * sizeof(size_t));
    size_t *tabR = malloc(nbElementsR * sizeof(size_t));

    for (size_t i = firstIndex; i < middleIndex; i++)
    {
        tabL[i - firstIndex] = tab[i];
    }
    for (size_t i = middleIndex; i < lastIndex; i++)
    {
        tabR[i - middleIndex] = tab[i];
    }

    size_t indexL = 0;
    size_t indexR = 0;
    size_t i = firstIndex;

    while (i < lastIndex)
    {
        if (indexL == nbElementsL)
        {
            tab[i] = tabR[indexR];
            indexR++;
        }
        else if (indexR == nbElementsR)
        {
            tab[i] = tabL[indexL];
            indexL++;
        }
        else if (tabL[indexL] < tabR[indexR])
        {
            tab[i] = tabL[indexL];
            indexL++;
        }
        else
        {
            tab[i] = tabR[indexR];
            indexR++;
        }
        i++;
    }
    free(tabL);
    free(tabR);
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

    mergeSort(tab, 0, taille);

    for (size_t i = 0; i < taille; i++)
    {
        printf("%ld ", tab[i]);
    }
    printf("\n");

    free(tab);
    return 0;
}