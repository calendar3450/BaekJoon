import math
n = int(input())
left, right = 0 , 2**32

while left<right:
    mid = (left + right) //2
    if mid**2 >=n:
        right = mid
    else:
        left = mid+1

print(left)