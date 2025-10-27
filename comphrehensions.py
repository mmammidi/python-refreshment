import heapq
import math
data = [1,3,6,4,10,12,13,5]

result = [x for x in data if x > 5]
#print(result)

newresult = [x * 5 for x in data if x > 5]

result2 = (x for x in data if x > 2)

for val in result2: 
   print(val)

#print(newresult)

result = [x*x for x in range(1,10)]
print(result)
print(math.prod(range(1,8)))
newlist = [-1,-2,-5,1,3,6,4,2,5,7]
result3 = heapq.nlargest(3, newlist)
print(result3)
print(math.prod(result3))