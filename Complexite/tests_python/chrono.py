import time
import random


def generateRandomArray(size):
    print("generate random array of size {}".format(size))
    rep = [random.randint(0, size) for _ in range(size)]
    print("array generated")
    return rep


def tabRandChrono(sort, size):
    arr = generateRandomArray(size)
    return actionChrono(sort, arr)


def actionChrono(action, arr):
    begin = time.time()
    action(arr)
    end = time.time()
    print("Time for tab of length {}: {}".format(len(arr), end - begin))
    return end - begin
