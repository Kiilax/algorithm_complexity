public class trirapide {
    public static void main(String[] args) {
        if (args.length != 2) {
            System.out.println("Usage: java trirapide <order> <size>");
            return;
        }

        String order = args[0];
        int size = Integer.parseInt(args[1]);

        // Générer le tableau en fonction de l'ordre
        int[] array = generateArray(order, size);

        // Effectuer le tri rapide à trois voies
        quickSort3Way(array, 0, array.length - 1);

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
     * Implémente le tri rapide à trois voies avec un pivot aléatoire.
     */
    private static void quickSort3Way(int[] array, int low, int high) {
        if (low >= high) return;

        // Choisir un pivot aléatoire
        int pivotIndex = low + (int) (Math.random() * (high - low + 1));
        swap(array, low, pivotIndex); // Mettre le pivot au début

        int pivot = array[low];
        int lt = low, gt = high, i = low + 1;

        while (i <= gt) {
            if (array[i] < pivot) {
                swap(array, lt++, i++);
            } else if (array[i] > pivot) {
                swap(array, i, gt--);
            } else {
                i++;
            }
        }

        // Appels récursifs pour les sous-tableaux
        quickSort3Way(array, low, lt - 1);
        quickSort3Way(array, gt + 1, high);
    }

    /**
     * Échange deux éléments dans un tableau.
     */
    private static void swap(int[] array, int i, int j) {
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }
}