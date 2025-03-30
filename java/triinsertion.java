public class triinsertion {
    public static void triParInsertion(int[] tableau) {
        for (int i = 1; i < tableau.length; i++) {
            int key = tableau[i];
            int j = i - 1;
            while (j >= 0 && tableau[j] > key) {
                tableau[j + 1] = tableau[j];
                j--;
            }
            tableau[j + 1] = key;
        }
    }
}
