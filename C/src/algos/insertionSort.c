#include "../headers/insertionSort.h"

void insertion_sort(size_t *array, size_t size)
{
    // don't use the readArray, writeArray and compare functions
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

void insertion_sort_count(size_t *array, size_t size, OperationCounts *counter)
{
    size_t i, j, key;

    for (i = 1; i < size; i++)
    {
        j = i - 1;
        key = readArray(array, i, &counter->readCount);

        while (j != (size_t)-1 && compare(key, readArray(array, j, &counter->readCount), &counter->compareCount))
        {
            writeArray(array, readArray(array, j, &counter->readCount), j + 1, &counter->writeCount);
            j--;
        }
        writeArray(array, key, j + 1, &counter->writeCount);
    }
}
