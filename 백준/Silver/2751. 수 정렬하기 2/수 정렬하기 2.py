import sys
n=int(sys.stdin.readline())
arr=[]
for i in range(n):
    p=int(sys.stdin.readline())
    arr.append(p)
arr=sorted(arr)
for i in range(n):
    print(arr[i])
    