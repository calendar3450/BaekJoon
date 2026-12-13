n=int(input())
d=[-1]*1001
d[1]=1
d[2]=0
d[3]=1
for i in range(4,1001):
    if d[i-1] and d[i-3]:
        d[i]=0
    else:
        d[i]=1
print('CY' if d[n]==0 else 'SK')