package Generator;

import java.util.Random;

public class ArrayGenerator {
    public int[] GenerateArray(int size, String order) {
        switch (order) {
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

    private int[] GenerateRandomArray(int size) {
        Random random = new Random();
        int[] array = new int[size];
        for (int i = 0; i < size; i++) {
            array[i] = random.nextInt(size);
        }
        return array;
    }

    private int[] GenerateSortedArray(int size) {
        int[] array = new int[size];
        for (int i = 0; i < size; i++) {
            array[i] = i;
        }
        return array;
    }

    private int[] GenerateConstantArray(int size) {
        int[] array = new int[size];
        for (int i = 0; i < size; i++) {
            array[i] = 1;
        }
        return array;
    }

    private int[] GenerateReverseSortedArray(int size) {
        int[] array = new int[size];
        for (int i = 0; i < size; i++) {
            array[i] = size - i;
        }
        return array;
    }
}
