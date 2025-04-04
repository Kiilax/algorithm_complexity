package Algorithms;

import java.util.Random;

public class QuickSort {
    private Random _random = new Random();

    public void Sort(int[] array) {
        // Shuffle the array for probabilistic guarantee against worst-case scenario
        Shuffle(array);
        Sort(array, 0, array.length - 1);
    }

    private void Sort(int[] array, int low, int high) {
        if (low < high) {
            // 3-way partition
            int[] partitionResult = Partition(array, low, high);
            int lt = partitionResult[0];
            int gt = partitionResult[1];

            // Recursively sort elements before lt and after gt
            Sort(array, low, lt - 1);
            Sort(array, gt + 1, high);
        }
    }

    private int[] Partition(int[] array, int low, int high) {
        int pivot = array[low];
        int lt = low;
        int gt = high;
        int i = low + 1;

        while (i <= gt) {
            if (array[i] < pivot) {
                Swap(array, lt, i);
                lt++;
                i++;
            } else if (array[i] > pivot) {
                Swap(array, i, gt);
                gt--;
            } else {
                i++;
            }
        }

        return new int[] { lt, gt };
    }

    private void Swap(int[] array, int i, int j) {
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }

    private void Shuffle(int[] array) {
        int n = array.length;
        for (int i = 0; i < n; i++) {
            // Randomly swap current element with any element after it
            int r = i + _random.nextInt(n - i);
            Swap(array, i, r);
        }
    }
}