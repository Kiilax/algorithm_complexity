#include "mergeSort.h"

size_t readCount = 0;
size_t writeCount = 0;
size_t compareCount = 0;

void mergeSort(size_t *tab, size_t firstIndex, size_t lastIndex)
{
    if (firstIndex >= lastIndex - 1)
        return;

    size_t middleIndex = (firstIndex + lastIndex) / 2;

    mergeSort(tab, firstIndex, middleIndex);
    mergeSort(tab, middleIndex, lastIndex);

    merge(tab, firstIndex, middleIndex, lastIndex);
}

void merge(size_t *tab, size_t firstIndex, size_t middleIndex, size_t lastIndex)
{
    size_t nbElementsL = middleIndex - firstIndex;
    size_t nbElementsR = lastIndex - middleIndex;

    size_t *tabL = malloc(nbElementsL * sizeof(size_t));
    size_t *tabR = malloc(nbElementsR * sizeof(size_t));

    for (size_t i = firstIndex; i < middleIndex; i++)
    {
        writeArray(tabL, readArray(tab, i), i - firstIndex);
    }
    for (size_t i = middleIndex; i < lastIndex; i++)
    {
        writeArray(tabR, readArray(tab, i), i - middleIndex);
    }

    size_t indexL = 0;
    size_t indexR = 0;
    size_t i = firstIndex;

    while (i < lastIndex)
    {
        if (indexL == nbElementsL)
        {
            writeArray(tab, readArray(tabR, indexR), i);
            indexR++;
        }
        else if (indexR == nbElementsR)
        {
            writeArray(tab, readArray(tabL, indexL), i);
            indexL++;
        }
        else if (compare(readArray(tabL, indexL), readArray(tabR, indexR)))
        {
            writeArray(tab, readArray(tabL, indexL), i);
            indexL++;
        }
        else
        {
            writeArray(tab, readArray(tabR, indexR), i);
            indexR++;
        }
        i++;
    }
    free(tabL);
    free(tabR);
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
    initCSV("data/mergeSort_uniform.csv");
    initCSV("data/mergeSort_sorted.csv");
    initCSV("data/mergeSort_constant.csv");

    for (int i = 0; i < 1000; i++)
    {
        size_t *tab = malloc(taille * sizeof(size_t));

        // --- 1️⃣ TABLEAUX UNIFORMES (ALÉATOIRES) ---
        for (size_t j = 0; j < taille; j++)
        {
            tab[j] = rand() % 100;
        }
        mergeSort(tab, 0, taille);
        saveToCSV("data/mergeSort_uniform.csv", taille, readCount, writeCount, compareCount);
        resetCounters();

        // --- 2️⃣ TABLEAUX TRIÉS ---
        for (size_t j = 0; j < taille; j++)
        {
            tab[j] = j; // Valeurs croissantes
        }
        mergeSort(tab, 0, taille);
        saveToCSV("data/mergeSort_sorted.csv", taille, readCount, writeCount, compareCount);
        resetCounters();

        // --- 3️⃣ TABLEAUX CONSTANTS ---
        size_t value = rand() % 100; // Valeur unique pour tout le tableau
        for (size_t j = 0; j < taille; j++)
        {
            tab[j] = value;
        }
        mergeSort(tab, 0, taille);
        saveToCSV("data/mergeSort_constant.csv", taille, readCount, writeCount, compareCount);
        resetCounters();

        free(tab);
        taille += 10;
    }

    printf("Tests terminés, fichiers CSV générés !\n");

    return 0;
}