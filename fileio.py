
from itertools import product
import heapq
from math import prod

def readfile():
    with open("C:\\test\\test1.txt", "r") as f:
        content = f.read()
        print(content)

def createandreadfile():
    with open("C:\\test\\test2.txt", "r+") as f:
        f.write("this is new content")

    with open("C:\\test\\test2.txt", "r") as f2:
        content = f2.read()
        print(content)

def producttesting(numarray: list[int], n : int):
    nums = heapq.nlargest(n, numarray)
    total = 1
    for _ in nums:
        total = total * _
    
    return total




result = producttesting([-3,-2,7,4,-5,5,3,4],3)
print(result)

#createandreadfile()
