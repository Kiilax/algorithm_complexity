#include "../headers/mergeSort.h"
#include "../headers/algos.h"
void merge_sort(size_t *array, size_t size)
{
    mergeSort(array, 0, size);
}

void mergeSort(size_t *array, size_t firstIndex, size_t lastIndex)
{
    if (firstIndex >= lastIndex - 1)
        return;

    size_t middleIndex = (firstIndex + lastIndex) / 2;
    mergeSort(array, firstIndex, middleIndex);
    mergeSort(array, middleIndex, lastIndex);
    merge(array, firstIndex, middleIndex, lastIndex);
}

void merge(size_t *array, size_t firstIndex, size_t middleIndex, size_t lastIndex)
{
    size_t nbElementsL = middleIndex - firstIndex;
    size_t nbElementsR = lastIndex - middleIndex;

    size_t *tabL = malloc(nbElementsL * sizeof(size_t));
    size_t *tabR = malloc(nbElementsR * sizeof(size_t));

    if (!tabL || !tabR)
    {
        free(tabL);
        free(tabR);
        return;
    }

    memcpy(tabL, array + firstIndex, nbElementsL * sizeof(size_t));
    memcpy(tabR, array + middleIndex, nbElementsR * sizeof(size_t));

    size_t indexL = 0, indexR = 0, i = firstIndex;
    while (indexL < nbElementsL && indexR < nbElementsR)
    {
        array[i++] = (tabL[indexL] <= tabR[indexR]) ? tabL[indexL++] : tabR[indexR++];
    }

    while (indexL < nbElementsL)
        array[i++] = tabL[indexL++];
    while (indexR < nbElementsR)
        array[i++] = tabR[indexR++];

    free(tabL);
    free(tabR);
}

void merge_sort_count(size_t *array, size_t size, OperationCounts *counter)
{
    mergeSort_count(array, 0, size, counter);
}

void mergeSort_count(size_t *array, size_t firstIndex, size_t lastIndex, OperationCounts *counter)
{
    if (firstIndex >= lastIndex - 1)
        return;

    size_t middleIndex = (firstIndex + lastIndex) / 2;
    mergeSort_count(array, firstIndex, middleIndex, counter);
    mergeSort_count(array, middleIndex, lastIndex, counter);
    merge_count(array, firstIndex, middleIndex, lastIndex, counter);
}

void merge_count(size_t *array, size_t firstIndex, size_t middleIndex, size_t lastIndex, OperationCounts *counter)
{
    size_t nbElementsL = middleIndex - firstIndex;
    size_t nbElementsR = lastIndex - middleIndex;

    size_t *tabL = malloc(nbElementsL * sizeof(size_t));
    size_t *tabR = malloc(nbElementsR * sizeof(size_t));

    if (!tabL || !tabR)
    {
        free(tabL);
        free(tabR);
        return;
    }

    for (size_t i = 0; i < nbElementsL; i++)
    {
        tabL[i] = readArray(array, firstIndex + i, &counter->readCount);
    }
    for (size_t i = 0; i < nbElementsR; i++)
    {
        tabR[i] = readArray(array, middleIndex + i, &counter->readCount);
    }

    size_t indexL = 0, indexR = 0, i = firstIndex;
    while (indexL < nbElementsL && indexR < nbElementsR)
    {
        size_t leftValue = readArray(tabL, indexL, &counter->readCount);
        size_t rightValue = readArray(tabR, indexR, &counter->readCount);

        if (compare(leftValue, rightValue, &counter->compareCount))
        {
            writeArray(array, leftValue, i++, &counter->writeCount);
            indexL++;
        }
        else
        {
            writeArray(array, rightValue, i++, &counter->writeCount);
            indexR++;
        }
    }

    while (indexL < nbElementsL)
    {
        size_t leftValue = readArray(tabL, indexL++, &counter->readCount);
        writeArray(array, leftValue, i++, &counter->writeCount);
    }
    while (indexR < nbElementsR)
    {
        size_t rightValue = readArray(tabR, indexR++, &counter->readCount);
        writeArray(array, rightValue, i++, &counter->writeCount);
    }

    free(tabL);
    free(tabR);
}
