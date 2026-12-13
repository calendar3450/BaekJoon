import sys
a,b=map(int,sys.stdin.readline().split())
arr=list(map(int,sys.stdin.readline().split()))

start = 0
end = max(arr)

result=0
while start <=end:
    total = 0
    mid = (start+end)//2
    for x in arr:
        if x>mid:
            total=total+(x-mid)
    if total <b:
        end=mid-1
    else:
        result = mid
        start = mid+1
print(result)
