#pragma once
#include "std.h"
#include "utils.h"

void quick_sort(size_t *array, size_t size);
void quick_sort_shuffle(size_t *array, size_t size);
void quickSort(size_t *array, size_t firstIndex, size_t lastIndex);
size_t partition(size_t *array, size_t firstIndex, size_t lastIndex);

void quick_sort_count(size_t *array, size_t size, OperationCounts *counter);
void quickSort_count(size_t *array, size_t firstIndex, size_t lastIndex, OperationCounts *counter);
size_t partition_count(size_t *array, size_t firstIndex, size_t lastIndex, OperationCounts *counter);

void quick_sort_3way(size_t *array, size_t size);
void quickSort_3way(size_t *array, size_t firstIndex, size_t lastIndex);