
#pragma once
#include "std.h"
typedef struct OperationCounts
{
    size_t readCount;
    size_t writeCount;
    size_t compareCount;
} OperationCounts;

void shuffle(size_t *array, size_t size);

// Complexity utils
size_t readArray(size_t *array, size_t index, size_t *readCount);
void writeArray(size_t *array, size_t value, size_t index, size_t *writeCount);
bool compare(size_t lowestValue, size_t highestValue, size_t *compareCount);
void resetCounters(OperationCounts *counter);

// Array generators

size_t generate_array(size_t *array, size_t size, const char *order);
void generate_random_array(size_t *array, size_t size);
void generate_sorted_array(size_t *array, size_t size);
void generate_constant_array(size_t *array, size_t size);
void generate_reverse_sorted_array(size_t *array, size_t size);