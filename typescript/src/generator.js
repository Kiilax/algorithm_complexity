"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.default = generateArray;
function generateRandomArray(size) {
    return Array.from({ length: size }, () => Math.floor(Math.random() * size));
}
function generateSortedArray(size) {
    return Array.from({ length: size }, (_, i) => i);
}
function generateConstantArray(size) {
    return Array.from({ length: size }, () => 1);
}
function generateReverseSortedArray(size) {
    return Array.from({ length: size }, (_, i) => size - i);
}
function generateArray(size, order) {
    switch (order) {
        case "random":
            return generateRandomArray(size);
        case "sorted":
            return generateSortedArray(size);
        case "constant":
            return generateConstantArray(size);
        case "reverse":
            return generateReverseSortedArray(size);
        default:
            return [];
    }
}
