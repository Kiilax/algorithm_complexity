import java.util.Random;

public class trirapide {

    static int read = 0;
    static int write = 0;
    static int compare = 0;

    public static void quickSort(int[] array, int low, int high) {
        if (low < high) {
            int pivotIndex = partition(array, low, high);
            quickSort(array, low, pivotIndex - 1);
            quickSort(array, pivotIndex + 1, high);
        }
    }

    private static int partition(int[] array, int low, int high) {
        int pivot = array[high];
        read++; // Reading pivot
        int i = low - 1;

        for (int j = low; j < high; j++) {
            read++; // Reading array[j]
            compare++; // Comparing array[j] with pivot
            if (array[j] <= pivot) {
                i++;
                swap(array, i, j);
            }
        }
        swap(array, i + 1, high);
        return i + 1;
    }

    private static void swap(int[] array, int a, int b) {
        write += 2; // Writing during swap
        int temp = array[a];
        array[a] = array[b];
        array[b] = temp;
    }

    public static void main(String[] args) {
        if (args.length != 1) {
            System.out.println("Please provide the array size as a command-line argument.");
            return;
        }

        int size = Integer.parseInt(args[0]);
        Random rand = new Random();
        int[] array = new int[size];
        for (int i = 0; i < size; i++) {
            array[i] = rand.nextInt(size + 1);
        }

        System.out.println("Original Array:");
        printArray(array);

        quickSort(array, 0, array.length - 1);

        System.out.println("Sorted Array:");
        printArray(array);

        System.out.println("Reads: " + read + ", Writes: " + write + ", Compares: " + compare);
    }

    private static void printArray(int[] array) {
        for (int num : array) {
            System.out.print(num + " ");
        }
        System.out.println();
    }
}
