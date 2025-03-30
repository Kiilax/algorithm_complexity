export default function quickSort(array: number[]): void {
  shuffle(array);
  quickSort3WayRecursive(array, 0, array.length);
}

function quickSort3WayRecursive(
  array: number[],
  firstIndex: number,
  lastIndex: number
): void {
  if (firstIndex >= lastIndex) {
    return;
  }

  let lt = firstIndex;
  let gt = lastIndex - 1;
  let i = firstIndex;
  const pivot = array[firstIndex];

  while (i <= gt) {
    if (array[i] < pivot) {
      [array[lt], array[i]] = [array[i], array[lt]];
      lt++;
      i++;
    } else if (array[i] > pivot) {
      [array[i], array[gt]] = [array[gt], array[i]];
      gt--;
    } else {
      i++;
    }
  }

  quickSort3WayRecursive(array, firstIndex, lt);
  quickSort3WayRecursive(array, gt + 1, lastIndex);
}

function shuffle(array: number[]): void {
  for (let i = array.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [array[i], array[j]] = [array[j], array[i]];
  }
}

