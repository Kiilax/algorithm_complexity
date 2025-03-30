#include "std.h"
#include "utils.h"

// COMPLEXITY UTILS

size_t readArray(size_t *array, size_t index, size_t *readCount)
{
    (*readCount)++;
    return array[index];
}

void writeArray(size_t *array, size_t value, size_t index, size_t *writeCount)
{
    (*writeCount)++;
    array[index] = value;
}

bool compare(size_t lowestValue, size_t highestValue, size_t *compareCount)
{
    (*compareCount)++;
    return lowestValue < highestValue;
}

void resetCounters(size_t *readCount, size_t *writeCount, size_t *compareCount)
{
    *readCount = 0;
    *writeCount = 0;
    *compareCount = 0;
}

// ARRAY GENERATORS

void generate_random_array(size_t *array, size_t size)
{
    for (size_t i = 0; i < size; i++)
    {
        array[i] = rand() % 100; // Generates numbers between 0 and 99
    }
}

void generate_sorted_array(size_t *array, size_t size)
{
    for (size_t i = 0; i < size; i++)
    {
        array[i] = i;
    }
}

void generate_constant_array(size_t *array, size_t size)
{
    for (size_t i = 0; i < size; i++)
    {
        array[i] = 42; // Arbitrary constant value
    }
}

void generate_reverse_sorted_array(size_t *array, size_t size)
{
    for (size_t i = 0; i < size; i++)
    {
        array[i] = size - i - 1;
    }
}

size_t generate_array(size_t *array, size_t size, const char *order)
{
    if (strcmp(order, "random") == 0)
    {
        generate_random_array(array, size);
    }
    else if (strcmp(order, "sorted") == 0)
    {
        generate_sorted_array(array, size);
    }
    else if (strcmp(order, "constant") == 0)
    {
        generate_constant_array(array, size);
    }
    else if (strcmp(order, "reverse") == 0)
    {
        generate_reverse_sorted_array(array, size);
    }
    else
    {
        return 0; // Invalid order type
    }
    return 1; // Success
}
