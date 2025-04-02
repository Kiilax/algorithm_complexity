public class trifusion {
    public static void main(String[] args) {
        if (args.length != 3) {
            System.out.println("Usage: java trifusion <order> <size>");
            return;
        }

        String order = args[0];
        int size = Integer.parseInt(args[1]);

        // Generate the array based on the order
        int[] array = generateArray(order, size);

        // Perform merge sort
        mergeSort(array, 0, array.length);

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

    private static void mergeSort(int[] array, int left, int right) {
        if (right - left <= 1) return;

        int mid = (left + right) / 2;
        mergeSort(array, left, mid);
        mergeSort(array, mid, right);
        merge(array, left, mid, right);
    }

    private static void merge(int[] array, int left, int mid, int right) {
        int[] temp = new int[right - left];
        int i = left, j = mid, k = 0;

        while (i < mid && j < right) {
            if (array[i] <= array[j]) {
                temp[k++] = array[i++];
            } else {
                temp[k++] = array[j++];
            }
        }

        while (i < mid) temp[k++] = array[i++];
        while (j < right) temp[k++] = array[j++];

        System.arraycopy(temp, 0, array, left, temp.length);
    }
}