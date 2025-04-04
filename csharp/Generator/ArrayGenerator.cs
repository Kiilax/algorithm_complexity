using System;

namespace csharp.Generator
{

    public static class ArrayGenerator
    {
        public static int[] GenerateArray(int size, string order)
        {
            switch (order)
            {
                case "random":
                    return GenerateRandomArray(size);
                case "sorted":
                    return GenerateSortedArray(size);
                case "constant":
                    return GenerateConstantArray(size);
                case "reverse":
                    return GenerateReverseSortedArray(size);
                default:
                    return null;
            }
        }

        private static int[] GenerateRandomArray(int size)
        {
            var random = new Random();
            var array = new int[size];
            for (int i = 0; i < size; i++)
            {
                array[i] = random.Next(size);
            }
            return array;
        }

        private static int[] GenerateSortedArray(int size)
        {
            var array = new int[size];
            for (int i = 0; i < size; i++)
            {
                array[i] = i;
            }
            return array;
        }

        private static int[] GenerateConstantArray(int size)
        {
            var array = new int[size];
            for (int i = 0; i < size; i++)
            {
                array[i] = 1;
            }
            return array;
        }

        private static int[] GenerateReverseSortedArray(int size)
        {
            var array = new int[size];
            for (int i = 0; i < size; i++)
            {
                array[i] = size - i;
            }
            return array;
        }
    }
}