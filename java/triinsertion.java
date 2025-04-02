public class triinsertion {
    public static void main(String[] args) {
        if (args.length != 3) {
            System.out.println("Usage: java triinsertion <order> <size>");
            return;
        }

        String order = args[0];
        int size = Integer.parseInt(args[1]);

        // Generate the array based on the order
        int[] array = generateArray(order, size);

        // Perform insertion sort
        insertionSort(array);

        // Print sorted array (optional, for debugging)
        // System.out.println(Arrays.toString(array));
    }

    private static int[] generateArray(String order, int size) {
        int[] array = new int[size];
        switch (order) {
            case "sorted":
                for (int i = 0; i < size; i++) array[i] = i;
                break;
            case "reverse":
                for (int i = 0; i < size; i++) array[i] = size - i - 1;
                break;
            case "random":
                java.util.Random rand = new java.util.Random();
                for (int i = 0; i < size; i++) array[i] = rand.nextInt(size);
                break;
            case "constant":
                for (int i = 0; i < size; i++) array[i] = 1;
                break;
            default:
                throw new IllegalArgumentException("Unknown order: " + order);
        }
        return array;
    }

    private static void insertionSort(int[] array) {
        for (int i = 1; i < array.length; i++) {
            int key = array[i];
            int j = i - 1;
            while (j >= 0 && array[j] > key) {
                array[j + 1] = array[j];
                j--;
            }
            array[j + 1] = key;
        }
    }
}