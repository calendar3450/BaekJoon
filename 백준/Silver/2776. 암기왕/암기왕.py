n=int(input())

def binary(start,end,array,target):
    if start>end:
        return print(0)
    
    mid=(start+end)//2
    
    if array[mid] == target:
        return print(1)
    
    elif array[mid] > target:
        return binary(start,mid-1,array,target)
    
    else:
        return binary(mid+1,end,array,target)
    
for i in range(n):
    a=int(input())
    d1=list(map(int,input().split()))
    b=int(input())
    d2=list(map(int,input().split()))
    d1.sort()
    for j in d2:
        binary(0,len(d1)-1,d1,j)