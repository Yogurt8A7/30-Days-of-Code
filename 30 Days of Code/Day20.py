#!/bin/python3

import math
import os
import random
import re
import sys




n = int(input().strip())

a = list(map(int, input().rstrip().split()))
def bubble_sort(a):
    steps = 0
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                steps += 1
                swapped = True
        if not swapped:
            break
    return a, steps
a, steps = bubble_sort(a)
print(f"Array is sorted in {steps} swaps")
print("First Element:", a[0])
print("Last Element:",a[-1])
    
