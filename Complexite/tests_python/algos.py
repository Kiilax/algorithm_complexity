#!/usr/bin/env python3
import sys
from chrono import tabRandChrono, actionChrono
from math import log
from random import choice, shuffle


class Bubble:
    def __init__(self):
        self.name = "Tri de la honte (bubble sort)"
        self.complexity = "O(n^2)"

    def action(self, arr):
        n = len(arr)
        for i in range(n):
            for j in range(n-1, i, -1):
                if arr[j] < arr[j-1]:
                    arr[j], arr[j-1] = arr[j-1], arr[j]

    def chrono(self, n):
        return tabRandChrono(self.action, n)

    def predict(self, n1, t1, n2):
        return t1 * (n2 / n1) ** 2


class Sort:
    def __init__(self):
        self.name = "Bon tri"
        self.complexity = "O(n log n)"

    def action(self, arr):
        arr.sort()

    def chrono(self, n):
        return tabRandChrono(self.action, n)

    def predict(self, n1, t1, n2):
        return t1 * n2 / n1 * log(n2 / n1, 2)


class Dichotomy:
    def __init__(self):
        self.name = "Recherche par dichotomie"
        self.complexity = "O(log n)"

    def action(self, arr):
        a = choice(arr)
        l = len(arr)
        while l > 1:
            m = l // 2
            if arr[m] < a:
                arr = arr[m:]
            else:
                arr = arr[:m]
            l = len(arr)

    def chrono(self, n):
        arr = [i for i in range(n)]
        return actionChrono(self.action, arr)

    def predict(self, n1, t1, n2):
        return t1 * log(n2 / n1, 2)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


class ShuffleSort:
    def __init__(self):
        self.name = "Shuffle sort"
        self.complexity = "O(n!)"

    def isSorted(self, arr):
        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                return False
        return True

    def action(self, arr):
        while not self.isSorted(arr):
            shuffle(arr)

    def chrono(self, n):
        return tabRandChrono(self.action, n)

    def predict(self, n1, t1, n2):
        return t1 * factorial(n2) / factorial(n1)
