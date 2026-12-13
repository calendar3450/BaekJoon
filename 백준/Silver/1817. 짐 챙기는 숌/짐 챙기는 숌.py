a,b=map(int,input().split())
if a==0:
    print(0)
else:
    d=list(map(int,input().split()))
    res=0
    weight=0
    for i in d:
        weight+=i
        if weight==b:
            weight=0
            res+=1
        elif weight>b:
            weight=i
            res+=1
    if weight>0:
        res+=1
    print(res)