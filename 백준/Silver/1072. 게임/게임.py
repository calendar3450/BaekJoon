x,y=map(int,input().split())
z=y*100//x
if z>98:
    print(-1)
else:
    result = 0
    left=1
    right=x
    while left<=right:
        mid=(left+right)//2
        if (y+mid)*100//(x+mid)<=z:
            left=mid+1
        else:
            right=mid-1
            result=mid
    print(result)