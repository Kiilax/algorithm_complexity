#include "quickSort.h"
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

size_t readCount = 0;
size_t writeCount = 0;
size_t compareCount = 0;

void quickSort(size_t *array, size_t firstIndex, size_t lastIndex)
{
    if (firstIndex < lastIndex)
    {
        size_t pivot = partition(array, firstIndex, lastIndex);
        quickSort(array, firstIndex, pivot);
        quickSort(array, pivot + 1, lastIndex);
    }
}

size_t partition(size_t *array, size_t firstIndex, size_t lastIndex)
{
    size_t pivot = readArray(array, lastIndex - 1);
    size_t i = firstIndex;

    for (size_t j = firstIndex; j < lastIndex - 1; j++)
    {
        if (readArray(array, j) <= pivot)
        {
            compare(1, 2);
            size_t temp = readArray(array, i);
            writeArray(array, readArray(array, j), i);
            writeArray(array, temp, j);
            i++;
        }
    }

    size_t temp = readArray(array, i);
    writeArray(array, readArray(array, lastIndex - 1), i);
    writeArray(array, temp, lastIndex - 1);

    return i;
}

size_t readArray(size_t *array, size_t index)
{
    readCount++;
    return array[index];
}

void writeArray(size_t *array, size_t value, size_t index)
{
    writeCount++;
    array[index] = value;
}

bool compare(size_t lowestValue, size_t highestValue)
{
    compareCount++;
    return lowestValue < highestValue;
}

void resetCounters()
{
    readCount = 0;
    writeCount = 0;
    compareCount = 0;
}

// Fonction pour enregistrer les résultats dans un fichier CSV
void saveToCSV(const char *filename, size_t taille, size_t readCount, size_t writeCount, size_t compareCount)
{
    FILE *file = fopen(filename, "a");

    if (file == NULL)
    {
        perror("Erreur lors de l'ouverture du fichier");
        return;
    }

    fprintf(file, "%ld,%ld,%ld,%ld\n", taille, readCount, writeCount, compareCount);
    fclose(file);
}

// Fonction pour initialiser les fichiers CSV avec les en-têtes
void initCSV(const char *filename)
{
    FILE *file = fopen(filename, "w");
    if (file != NULL)
    {
        fprintf(file, "Taille,ReadCount,WriteCount,CompareCount\n");
        fclose(file);
    }
}

int main(int argc, char *argv[])
{
    srand(time(NULL)); // Initialisation de la graine aléatoire

    size_t taille = 10;

    // Initialisation des fichiers CSV
    initCSV("data/quickSort_uniform.csv");
    initCSV("data/quickSort_sorted.csv");
    initCSV("data/quickSort_constant.csv");

    for (int i = 0; i < 1000; i++)
    {
        size_t *tab = malloc(taille * sizeof(size_t));

        // --- 1️⃣ TABLEAUX UNIFORMES (ALÉATOIRES) ---
        for (size_t j = 0; j < taille; j++)
        {
            tab[j] = rand() % 100;
        }
        quickSort(tab, 0, taille);
        saveToCSV("data/quickSort_uniform.csv", taille, readCount, writeCount, compareCount);
        resetCounters();

        // --- 2️⃣ TABLEAUX TRIÉS ---
        for (size_t j = 0; j < taille; j++)
        {
            tab[j] = j; // Valeurs croissantes
        }
        quickSort(tab, 0, taille);
        saveToCSV("data/quickSort_sorted.csv", taille, readCount, writeCount, compareCount);
        resetCounters();

        // --- 3️⃣ TABLEAUX CONSTANTS ---
        size_t value = rand() % 100; // Valeur unique pour tout le tableau
        for (size_t j = 0; j < taille; j++)
        {
            tab[j] = value;
        }
        quickSort(tab, 0, taille);
        saveToCSV("data/quickSort_constant.csv", taille, readCount, writeCount, compareCount);
        resetCounters();

        free(tab);
        taille += 10;
    }

    printf("Tests terminés, fichiers CSV générés !\n");

    return 0;
}
