a=int(input())
d=[]
dres=[]

for _ in range(a):
    n=int(input())
    d.append(n)
d.sort()

for i in d:
    res=4
    tmp=[i+1,i+2,i+3,i+4]
    for j in tmp:
        if j in d:
            res-=1
    dres.append(res)
print(min(dres))