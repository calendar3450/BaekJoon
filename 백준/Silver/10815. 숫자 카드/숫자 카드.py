import sys
n=int(sys.stdin.readline())
nlist=list(map(int,sys.stdin.readline().split()))
m=int(sys.stdin.readline())
mlist=list(map(int,sys.stdin.readline().split()))
d=[0]*(m)
nlist.sort()
def binalySearch(arr,target,start,end):
    mid=(start+end)//2
    if start>end:
        return None
    elif arr[mid]==target:
        return target
    elif arr[mid]>target:
        return binalySearch(arr,target,start,mid-1)
    elif arr[mid]<target:
        return binalySearch(arr,target,mid+1,end)
for i in range(m):
    if binalySearch(nlist,mlist[i],0,n-1)==None:
        d[i]=0
    else:
        d[i]=1
    print(d[i],end=' ')