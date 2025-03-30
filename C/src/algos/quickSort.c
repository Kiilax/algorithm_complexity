#include "../headers/quickSort.h"

void quick_sort(size_t *array, size_t size)
{
    shuffle(array, size);
    quickSort(array, 0, size);
}

void quickSort(size_t *array, size_t firstIndex, size_t lastIndex)
{
    if (firstIndex < lastIndex)
    {
        size_t pivot = partition(array, firstIndex, lastIndex);
        if (pivot > firstIndex)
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

void quick_sort_count(size_t *array, size_t size, OperationCounts *counter)
{
    shuffle(array, size);
    quickSort_count(array, 0, size, counter);
}

void quickSort_count(size_t *array, size_t firstIndex, size_t lastIndex, OperationCounts *counter)
{
    if (firstIndex < lastIndex)
    {
        size_t pivot = partition_count(array, firstIndex, lastIndex, counter);
        if (pivot > firstIndex)
            quickSort_count(array, firstIndex, pivot, counter);
        quickSort_count(array, pivot + 1, lastIndex, counter);
    }
}

size_t partition_count(size_t *array, size_t firstIndex, size_t lastIndex, OperationCounts *counter)
{
    size_t pivot = readArray(array, lastIndex - 1, &counter->readCount);
    size_t i = firstIndex;

    for (size_t j = firstIndex; j < lastIndex - 1; j++)
    {
        if (compare(readArray(array, j, &counter->readCount), pivot, &counter->compareCount))
        {

            size_t temp = readArray(array, i, &counter->readCount);
            writeArray(array, readArray(array, j, &counter->readCount), i, &counter->writeCount);
            writeArray(array, temp, j, &counter->writeCount);
            i++;
        }
    }

    size_t temp = readArray(array, i, &counter->readCount);
    writeArray(array, readArray(array, lastIndex - 1, &counter->readCount), i, &counter->writeCount);
    writeArray(array, temp, lastIndex - 1, &counter->writeCount);

    return i;
}
