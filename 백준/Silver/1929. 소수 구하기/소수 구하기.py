m,n=map(int,input().split())
d=[False,False]+[True]*(n-1)
for i in range(2,n+1):
    for j in range(2*i,n+1,i):
        d[j]=False
for i in range(m,len(d)):
    if d[i]:
        print(i)