#pragma once

#include "std.h"
#include "utils.h"

void merge_sort(size_t *tab, size_t taille);
void mergeSort(size_t *tab, size_t firstIndex, size_t lastIndex);
void merge(size_t *tab, size_t firstIndex, size_t middleIndex, size_t lastIndex);

void merge_sort_count(size_t *array, size_t size, OperationCounts *counter);
void mergeSort_count(size_t *array, size_t firstIndex, size_t lastIndex, OperationCounts *counter);
void merge_count(size_t *array, size_t firstIndex, size_t middleIndex, size_t lastIndex, OperationCounts *counter);