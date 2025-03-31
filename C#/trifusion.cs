using System;
using System.Diagnostics;

class Program
{
    static int Read = 0, Write = 0, Compare = 0;

    static void Main(string[] args)
    {
        // Lire le tableau d'entrée à partir de stdin
        string input = Console.ReadLine();
        Console.WriteLine($"Input read: {input}"); // Ajout d'un log pour vérifier l'entrée

        int[] array = Array.ConvertAll(input.Split(), int.Parse);

        // Afficher le tableau avant le tri
        Console.WriteLine($"Array before sorting: {string.Join(" ", array)}");

        // Réinitialiser les compteurs
        ResetCounters();

        // Mesurer le temps d'exécution
        var stopwatch = Stopwatch.StartNew();
        MergeSort(array, 0, array.Length - 1);
        stopwatch.Stop();

        // Afficher le tableau trié et les métriques
        Console.WriteLine($"{string.Join(" ", array)},{stopwatch.Elapsed.TotalSeconds:F10},{Read},{Write},{Compare}");
    }

    static void MergeSort(int[] array, int left, int right)
    {
        if (left < right)
        {
            int mid = left + (right - left) / 2;

            MergeSort(array, left, mid);
            MergeSort(array, mid + 1, right);
            Merge(array, left, mid, right);
        }
    }

    static void Merge(int[] array, int left, int mid, int right)
    {
        int n1 = mid - left + 1;
        int n2 = right - mid;

        int[] L = new int[n1];
        int[] R = new int[n2];

        for (int i = 0; i < n1; i++)
        {
            L[i] = array[left + i];
            Read++;
        }
        for (int j = 0; j < n2; j++)
        {
            R[j] = array[mid + 1 + j];
            Read++;
        }

        int k = left, iL = 0, iR = 0;

        while (iL < n1 && iR < n2)
        {
            Compare++;
            if (L[iL] <= R[iR])
            {
                array[k] = L[iL];
                iL++;
            }
            else
            {
                array[k] = R[iR];
                iR++;
            }
            Write++;
            k++;
        }

        while (iL < n1)
        {
            array[k] = L[iL];
            iL++;
            k++;
            Write++;
        }

        while (iR < n2)
        {
            array[k] = R[iR];
            iR++;
            k++;
            Write++;
        }
    }

    static void ResetCounters()
    {
        Read = 0;
        Write = 0;
        Compare = 0;
    }
}
