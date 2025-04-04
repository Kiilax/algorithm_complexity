import Algorithms.*;
import Generator.ArrayGenerator;

class Main {
    public static void main(String[] args) {
        if (args.length != 3) {
            System.out.println("Usage: java Main <algorithm> <order> <size>");
            System.out.println("Algorithm: i (Insertion), q (Quick), m (Merge)");
            System.out.println("Order: a (Ascending), d (Descending), r (Random)");
            System.out.println("Size: Positive integer");
            return;
        }

        String algo = args[0];
        String order = args[1];
        String sizeStr = args[2];

        if (sizeStr == null || !sizeStr.matches("\\d+")) {
            System.out.println("Size must be a positive integer.");
            return;
        }
        ArrayGenerator arrayGenerator = new ArrayGenerator();
        int[] array = arrayGenerator.GenerateArray(Integer.parseInt(sizeStr), order);
        if (array == null) {
            System.out.println("Invalid order type.");
        }

        switch (algo) {
            case "i":
                InsertionSort insertionSort = new InsertionSort();
                insertionSort.Sort(array);
                break;
            case "q":
                QuickSort quickSort = new QuickSort();
                quickSort.Sort(array);
                break;
            case "m":
                MergeSort mergeSort = new MergeSort();
                mergeSort.Sort(array);
                break;
            default:
                System.out.println("Invalid algorithm type.");
                break;
        }
    }
}
