n=int(input())
d=[]
i=1
for _ in range(n):
    a=input()
    da=list(a)
    da.reverse()
    d.append(da)
while True:
    diff=[]
    for j in range(n):
        tmp=''
        for k in range(i):
            tmp+=d[j][k]
        diff.append(tmp)
    if len(diff)==len(set(diff)):
        print(i)
        break
    else:
        i+=1