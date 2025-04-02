"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
function mergeSort(array) {
    mergeSortRecursive(array, 0, array.length);
}
exports.default = mergeSort;
function mergeSortRecursive(array, firstIndex, lastIndex) {
    if (firstIndex >= lastIndex - 1) {
        return;
    }
    const middleIndex = Math.floor((firstIndex + lastIndex) / 2);
    mergeSortRecursive(array, firstIndex, middleIndex);
    mergeSortRecursive(array, middleIndex, lastIndex);
    merge(array, firstIndex, middleIndex, lastIndex);
}
function merge(array, firstIndex, middleIndex, lastIndex) {
    const nbElementsL = middleIndex - firstIndex;
    const nbElementsR = lastIndex - middleIndex;
    const leftArray = new Array(nbElementsL);
    const rightArray = new Array(nbElementsR);
    // Copy data to temp arrays
    for (let i = 0; i < nbElementsL; i++) {
        leftArray[i] = array[firstIndex + i];
    }
    for (let j = 0; j < nbElementsR; j++) {
        rightArray[j] = array[middleIndex + j];
    }
    let indexL = 0;
    let indexR = 0;
    let i = firstIndex;
    // Merge the temp arrays back into array[firstIndex..lastIndex-1]
    while (indexL < nbElementsL && indexR < nbElementsR) {
        array[i++] =
            leftArray[indexL] <= rightArray[indexR]
                ? leftArray[indexL++]
                : rightArray[indexR++];
    }
    // Copy remaining elements of leftArray if any
    while (indexL < nbElementsL) {
        array[i++] = leftArray[indexL++];
    }
    // Copy remaining elements of rightArray if any
    while (indexR < nbElementsR) {
        array[i++] = rightArray[indexR++];
    }
}
