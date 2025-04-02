"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
function insertionSort(array) {
    for (let i = 1; i < array.length; i++) {
        let j = i - 1;
        const key = array[i];
        while (j !== -1 && key < array[j]) {
            array[j + 1] = array[j];
            j--;
        }
        array[j + 1] = key;
    }
}
exports.default = insertionSort;
