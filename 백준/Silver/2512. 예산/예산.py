import sys
a=int(sys.stdin.readline())
d=list(map(int,sys.stdin.readline().split()))
budget=int(sys.stdin.readline())
def binarySearch(n,arr,target,start,end):
    alter=list(arr)
    mid=(start+end)//2
    if start>end:
        return mid
    for i in range(n):
        if mid<=alter[i]:
            alter[i]=mid
    if sum(alter)>target:
        return binarySearch(n,arr,target,start,mid-1)
    elif sum(alter)<target:
        return binarySearch(n,arr,target,mid+1,end)
    else:
        return mid
if budget<min(d):
    print(budget//a)
else:
    print(binarySearch(a,d,budget,0,max(d)))