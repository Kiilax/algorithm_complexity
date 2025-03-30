import generateArray from "./generator";
import insertionSort from "./algos/insertion_sort";
import quickSort from "./algos/quick_sort";
import mergeSort from "./algos/merge_sort";

function main(): void {
  const args = process.argv.slice(2);
  if (args.length !== 3) {
    console.error("Usage: node main.js <algo> <order> <size>");
    process.exit(1);
  }
  const [algo, order, sizeStr] = args;
  const size = parseInt(sizeStr, 10);
  if (isNaN(size) || size <= 0) {
    console.error("Invalid size parameter.");
    process.exit(1);
  }

  const array = generateArray(size, order);
  if (!array) {
    console.error("Invalid order type.");
    process.exit(1);
  }

  switch (algo) {
    case "i":
      insertionSort(array);
      break;
    case "q":
      quickSort(array);
      break;
    case "m":
      mergeSort(array);
      break;
    default:
      console.error("Invalid algorithm type.");
      process.exit(1);
  }
}

main();

