#!/usr/bin/env python3

import algos


if __name__ == '__main__':
    dichotomy = algos.Dichotomy()
    bubble = algos.Bubble()
    sort = algos.Sort()
    shuffle = algos.ShuffleSort()
    my_algos = [dichotomy, bubble, sort, shuffle]
    while True:
        print("Choose an algorithm")
        for i in range(len(my_algos)):
            print("{}. {}".format(i + 1, my_algos[i].name))
        print("{}. Quit".format(len(my_algos) + 1))
        choice = input()
        if int(choice) in range(1, len(my_algos) + 1):
            algo = my_algos[int(choice) - 1]
            print("Choose a size")
            n1 = int(input())
            t1 = algo.chrono(n1)
            print("Choose another size")
            n2 = int(input())
            t2 = algo.predict(n1, t1, n2)
            print("Predicted time for tab of length {}: {}".format(n2, t2))
            t3 = algo.chrono(n2)
            print("Pourcentage d'erreur: {}%".format((t3 - t2) / t2 * 100))
        elif choice == "4":
            break
        else:
            print("Invalid choice")
        print()
