#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

void insertionSort(size_t *array, size_t size);

size_t readArray(size_t *array, size_t index);
void writeArray(size_t *array, size_t value, size_t index);
bool compare(size_t lowestValue, size_t highestValue);
