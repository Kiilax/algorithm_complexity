public class trifusion {
    public static void triFusion(int[] tableau, int debut, int fin) {
        if (debut < fin) {
            int milieu = (debut + fin) / 2;
            triFusion(tableau, debut, milieu);
            triFusion(tableau, milieu + 1, fin);
            fusion(tableau, debut, milieu, fin);
        }
    }

    public static void fusion(int[] tableau, int debut, int milieu, int fin) {
        int[] temp = new int[fin - debut + 1];
        int i = debut, j = milieu + 1, k = 0;

        while (i <= milieu && j <= fin) {
            if (tableau[i] <= tableau[j]) {
                temp[k++] = tableau[i++];
            } else {
                temp[k++] = tableau[j++];
            }
        }

        while (i <= milieu) {
            temp[k++] = tableau[i++];
        }

        while (j <= fin) {
            temp[k++] = tableau[j++];
        }

        for (i = 0; i < temp.length; i++) {
            tableau[debut + i] = temp[i];
        }
    }
}
