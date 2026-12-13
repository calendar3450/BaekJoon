import time

a=int(input())
arr=[]

for i in range(a):
    b,c=map(str,input().split())
    d=time.time()
    b=int(b)
    arr.append([b,d,c])
arr.sort()
for i in range(a):
    print(arr[i][0],arr[i][2])