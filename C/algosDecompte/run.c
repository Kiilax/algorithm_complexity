#include <stdio.h>
#include <stdlib.h>

int main()
{
    // Exécuter les algorithmes de tri
    printf("Exécution de 'bin/insertionSort'...\n");
    system("bin/insertionSort");

    printf("Exécution de 'bin/quickSort'...\n");
    system("bin/quickSort");

    printf("Exécution de 'bin/mergeSort'...\n");
    system("bin/mergeSort");

    // Exécuter le script R pour les graphiques
    printf("Exécution de 'Rscript graphique.R'...\n");
    system("Rscript graphique.R");

    printf("Toutes les commandes ont été exécutées avec succès !\n");

    return 0;
}