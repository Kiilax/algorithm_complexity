public class triinsertion {
    public static void main(String[] args) {
        if (args.length != 2) {
            System.out.println("Usage: java triinsertion <order> <size>");
            return;
        }

        String order = args[0];
        int size;
        try {
            size = Integer.parseInt(args[1]);
        } catch (NumberFormatException e) {
            System.out.println("Size must be an integer.");
            return;
        }

        // Générer le tableau en fonction de l'ordre
        int[] array = generateArray(order, size);

        // Effectuer le tri par insertion
        insertionSort(array);

        // Afficher le tableau trié (optionnel)
        System.out.println("Sorted array: " + java.util.Arrays.toString(array));
    }

    /**
     * Génère un tableau en fonction de l'ordre spécifié.
     */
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
                int value = 1;
                for (int i = 0; i < size; i++) array[i] = value;
                break;
            default:
                throw new IllegalArgumentException("Unknown order: " + order);
        }
        return array;
    }

    /**
     * Implémente le tri par insertion.
     */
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