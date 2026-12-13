m=int(input())
n=int(input())
res=[]
d=[False,False]+[True]*(n-1)
for i in range(2,n+1):
    for j in range(2*i,n+1,i):
        d[j]=False
        
for i in range(m,len(d)):
    if d[i]:
        res.append(i)
if len(res)==0:
    print(-1)
else:
    print(sum(res))
    print(min(res))