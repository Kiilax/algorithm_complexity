using System;
using System.Diagnostics;

public class TriRapide
{
    public static int Read = 0;
    public static int Write = 0;
    public static int Compare = 0;

    public static void ResetCounters()
    {
        Read = 0;
        Write = 0;
        Compare = 0;
    }

    private static void Swap(int[] array, int i, int j)
    {
        Write += 2;
        int temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }

    private static int Partition(int[] array, int low, int high)
    {
        int pivot = array[high];
        Read++;
        
        int i = low - 1;

        for (int j = low; j < high; j++)
        {
            Read++;
            Compare++;
            if (array[j] <= pivot)
            {
                i++;
                if (i != j)
                    Swap(array, i, j);
            }
        }
        
        Swap(array, i + 1, high);
        return i + 1;
    }

    public static void QuickSort(int[] array, int low, int high)
    {
        if (low < high)
        {
            int pi = Partition(array, low, high);
            QuickSort(array, low, pi - 1);
            QuickSort(array, pi + 1, high);
        }
    }

    public static void Main(string[] args)
    {
        if (args.Length != 1)
        {
            Console.WriteLine("Usage: dotnet run <array_size>");
            return;
        }

        int size = int.Parse(args[0]);
        int[] array = new int[size];
        Random rand = new Random();
        
        for (int i = 0; i < size; i++)
        {
            array[i] = rand.Next(size + 1);
        }

        ResetCounters();
        var stopwatch = Stopwatch.StartNew();
        QuickSort(array, 0, array.Length - 1);
        stopwatch.Stop();
        
        Console.WriteLine($"{size},{stopwatch.Elapsed.TotalSeconds},{Read},{Write},{Compare}");
    }
}