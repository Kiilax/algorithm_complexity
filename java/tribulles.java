public class tribulles {
    public static void main(String[] args) {
        if (args.length != 3) {
            System.out.println("Usage: java tribulles <order> <size>");
            return;
        }

        String order = args[0];
        int size = Integer.parseInt(args[1]);

        // Generate the array based on the order
        int[] array = generateArray(order, size);

        // Perform bubble sort
        bubbleSort(array);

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

    private static void bubbleSort(int[] array) {
        int n = array.length;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - i - 1; j++) {
                if (array[j] > array[j + 1]) {
                    int temp = array[j];
                    array[j] = array[j + 1];
                    array[j + 1] = temp;
                }
            }
        }
    }
}