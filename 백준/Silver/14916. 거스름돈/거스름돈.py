n=int(input())
res=0
if n==1 or n==3:
    print(-1)
else:
    if n%5==0:
        res=n//5
    else:
        while n%5!=0:
            n-=2
            res+=1
        res+=n//5
    print(res)