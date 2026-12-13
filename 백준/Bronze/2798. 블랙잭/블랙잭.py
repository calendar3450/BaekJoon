a,b=map(int,input().split())
result=0
d=list(map(int,input().split()))
for i in range(a):
    for j in range(i+1,a):
        for h in range(j+1,a):
            if d[i]+d[j]+d[h]<=b:
                result=max(result,d[i]+d[j]+d[h])
            else:
                continue
print(result)