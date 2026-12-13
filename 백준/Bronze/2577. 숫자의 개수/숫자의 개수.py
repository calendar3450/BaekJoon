a=int(input())
b=int(input())
c=int(input())
mul=a*b*c
arr=[0,0,0,0,0,0,0,0,0,0]
arr1=list(map(int,str(mul)))
for i in arr1:
    for j in range(10):
        if i == j:
            arr[j] +=1
for i in range(10):
    print(arr[i])