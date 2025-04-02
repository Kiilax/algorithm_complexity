public class trirapide {
    public static void main(String[] args) {
        if (args.length != 2) {
            System.out.println("Usage: java trirapide <order> <size>");
            return;
        }

        String order = args[0];
        int size = Integer.parseInt(args[1]);

        // Generate the array based on the order
        int[] array = generateArray(order, size);

        // Perform 3-way quick sort
        quickSort3Way(array, 0, array.length);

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

    private static void quickSort3Way(int[] array, int low, int high) {
        if (low >= high) return;

        int pivot = array[low];
        int lt = low, gt = high - 1;
        int i = low;

        while (i <= gt) {
            if (array[i] < pivot) {
                swap(array, lt++, i++);
            } else if (array[i] > pivot) {
                swap(array, i, gt--);
            } else {
                i++;
            }
        }

        quickSort3Way(array, low, lt);
        quickSort3Way(array, gt + 1, high);
    }

    private static void swap(int[] array, int i, int j) {
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }
}
