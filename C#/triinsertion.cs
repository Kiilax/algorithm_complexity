using System;
using System.Diagnostics;

class Program
{
    static void Main(string[] args)
    {
        if (args.Length != 2)
        {
            Console.WriteLine("Usage: triinsertion.exe <order> <size>");
            return;
        }

        string order = args[0];
        int size = int.Parse(args[1]);

        // Générer le tableau en fonction de l'ordre
        int[] array = GenerateArray(order, size);

        // Mesurer le temps d'exécution
        var stopwatch = Stopwatch.StartNew();
        InsertionSort(array);
        stopwatch.Stop();

        // Afficher les résultats
        Console.WriteLine($"Sorted array: {string.Join(", ", array)}");
        Console.WriteLine($"Execution time: {stopwatch.Elapsed.TotalSeconds:F6} seconds");
    }

    static int[] GenerateArray(string order, int size)
    {
        int[] array = new int[size];
        Random rand = new Random();

        switch (order)
        {
            case "sorted":
                for (int i = 0; i < size; i++) array[i] = i;
                break;
            case "reverse":
                for (int i = 0; i < size; i++) array[i] = size - i - 1;
                break;
            case "random":
                for (int i = 0; i < size; i++) array[i] = rand.Next(size);
                break;
            case "constant":
                int value = rand.Next(size);
                for (int i = 0; i < size; i++) array[i] = value;
                break;
            default:
                throw new ArgumentException("Unknown order type");
        }

        return array;
    }

    static void InsertionSort(int[] array)
    {
        for (int i = 1; i < array.Length; i++)
        {
            int key = array[i];
            int j = i - 1;

            while (j >= 0 && array[j] > key)
            {
                array[j + 1] = array[j];
                j--;
            }

            array[j + 1] = key;
        }
    }
}