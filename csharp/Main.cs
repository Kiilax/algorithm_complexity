using csharp.Generator;
using csharp.Algorithms;
using System;

namespace csharp
{
    class Program
    {
        static void Main(string[] args)
        {
            if (args.Length != 3)
            {
                Console.Error.WriteLine("Usage: mono <algo> <order> <size>");
                Environment.Exit(1);
            }

            string algo = args[0];
            string order = args[1];
            string sizeStr = args[2];

            if (!int.TryParse(sizeStr, out int size) || size <= 0)
            {
                Console.Error.WriteLine("Invalid size parameter.");
                Environment.Exit(1);
            }

            int[] array = ArrayGenerator.GenerateArray(size, order);
            if (array == null)
            {
                Console.Error.WriteLine("Invalid order type.");
                Environment.Exit(1);
            }

            switch (algo)
            {
                case "i":
                    InsertionSort.Sort(array);
                    break;
                case "q":
                    QuickSort.Sort(array);
                    break;
                case "m":
                    MergeSort.Sort(array);
                    break;
                default:
                    Console.Error.WriteLine("Invalid algorithm type.");
                    Environment.Exit(1);
                    break;
            }
        }
    }
}