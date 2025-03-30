function generateRandomArray(size: number): number[] {
  return Array.from({ length: size }, () => Math.floor(Math.random() * size));
}
function generateSortedArray(size: number): number[] {
  return Array.from({ length: size }, (_, i) => i);
}
function generateConstantArray(size: number): number[] {
  return Array.from({ length: size }, () => 1);
}
function generateReverseSortedArray(size: number): number[] {
  return Array.from({ length: size }, (_, i) => size - i);
}

export default function generateArray(size: number, order: string): number[] {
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

