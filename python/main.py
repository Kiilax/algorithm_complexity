import sys
from triinsertion import insertion_sort
from trirapide import quick_sort_3way as trirapide
from trifusion import sousTriFusion

def generate_array(size, order):
    if order == "random":
        return [i for i in range(size)]
    elif order == "reverse":
        return [i for i in range(size, 0, -1)]
    elif order == "sorted":
        return [i for i in range(size)]
    else:
        raise ValueError(f"Unknown order: {order}")

def main():
    if len(sys.argv) != 4:
        print("Usage: python main.py <algo> <order> <size>")
        sys.exit(1)

    algo = sys.argv[1]
    order = sys.argv[2]
    size = int(sys.argv[3])

    array = generate_array(size, order)

    if algo == 'i':
        insertion_sort(array)
    elif algo == 'q':
        trirapide(array, 0, len(array) - 1)
    elif algo == 'm':
        sousTriFusion(array, 0, len(array))
    else:
        print(f"Unknown algorithm: {algo}")
        sys.exit(1)

    print("Sorted array:", array)

if __name__ == "__main__":
    main()