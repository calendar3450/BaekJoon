arr=[]
a=int(input())

for i in range(a):
    x,y =map(int,input().split())
    arr.append([x,y])
arr.sort()
for o in range(a):
    print(arr[o][0],arr[o][1])