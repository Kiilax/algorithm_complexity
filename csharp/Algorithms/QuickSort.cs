using System;
namespace csharp.Algorithms
{
    public class QuickSort
    {
        private static readonly Random _random = new Random();

        public static void Sort(int[] array)
        {
            // Shuffle the array for probabilistic guarantee against worst-case scenario
            Shuffle(array);
            Sort(array, 0, array.Length - 1);
        }

        private static void Sort(int[] array, int low, int high)
        {
            if (low < high)
            {
                // 3-way partition
                (int lt, int gt) = Partition(array, low, high);

                // Recursively sort elements before lt and after gt
                Sort(array, low, lt - 1);
                Sort(array, gt + 1, high);
            }
        }

        private static (int lt, int gt) Partition(int[] array, int low, int high)
        {
            int pivot = array[low];
            int lt = low;
            int gt = high;
            int i = low + 1;

            while (i <= gt)
            {
                if (array[i] < pivot)
                {
                    Swap(ref array[lt], ref array[i]);
                    lt++;
                    i++;
                }
                else if (array[i] > pivot)
                {
                    Swap(ref array[i], ref array[gt]);
                    gt--;
                }
                else
                {
                    i++;
                }
            }

            return (lt, gt);
        }

        private static void Swap(ref int a, ref int b)
        {
            (a, b) = (b, a);
        }

        private static void Shuffle(int[] array)
        {
            int n = array.Length;
            for (int i = 0; i < n; i++)
            {
                // Randomly swap current element with any element after it
                int r = i + _random.Next(n - i);
                Swap(ref array[i], ref array[r]);
            }
        }
    }
}