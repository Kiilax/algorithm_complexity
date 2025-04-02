using System;
using System.Diagnostics;

class Program
{
    static int Read = 0, Write = 0, Compare = 0;

    static void Main(string[] args)
    {
        if (args.Length != 2)
        {
            Console.WriteLine("Usage: trirapide.exe <order> <size>");
            return;
        }

        string order = args[0];
        int size = int.Parse(args[1]);

        int[] array = GenerateArray(order, size);

        ResetCounters();

        var stopwatch = Stopwatch.StartNew();
        QuickSort.Sort3Way(array); // Utilisation de la méthode de tri rapide
        stopwatch.Stop();

        Console.WriteLine($"{stopwatch.Elapsed.TotalSeconds:F10},{Read},{Write},{Compare}");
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
                for (int i = 0; i < size; i++) array[i] = 1;
                break;
            default:
                throw new ArgumentException("Unknown order type");
        }
        return array;
    }

    static void ResetCounters()
    {
        Read = 0;
        Write = 0;
        Compare = 0;
    }
}

public static class QuickSort
{
    public static void Sort3Way(int[] array)
    {
        Shuffle(array);
        Sort3Way(array, 0, array.Length);
    }

    private static void Sort3Way(int[] array, int firstIndex, int lastIndex)
    {
        if (firstIndex >= lastIndex)
            return;

        int lt = firstIndex;
        int gt = lastIndex - 1;
        int i = firstIndex;
        int pivot = array[firstIndex];

        while (i <= gt)
        {
            if (array[i] < pivot)
            {
                Swap(array, lt++, i++);
            }
            else if (array[i] > pivot)
            {
                Swap(array, i, gt--);
            }
            else
            {
                i++;
            }
        }

        Sort3Way(array, firstIndex, lt);
        Sort3Way(array, gt + 1, lastIndex);
    }

    private static void Swap(int[] array, int i, int j)
    {
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }

    private static void Shuffle(int[] array)
    {
        Random rand = new Random();
        for (int i = array.Length - 1; i > 0; i--)
        {
            int j = rand.Next(i + 1);
            int temp = array[i];
            array[i] = array[j];
            array[j] = temp;
        }
    }
}
