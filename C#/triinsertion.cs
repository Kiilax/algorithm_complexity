using System;

class Program
{
    static void Main(string[] args)
    {
        int[] array = { 29, 10, 14, 37, 13 };
        InsertionSort(array);
        Console.WriteLine(string.Join(", ", array));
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