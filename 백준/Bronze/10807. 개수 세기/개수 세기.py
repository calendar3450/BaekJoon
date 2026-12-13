a=int(input())
d=[0]*201
lista=list(map(int,input().split()))
for i in range(a):
    if lista[i]>0:
        d[lista[i]+100]+=1
    else:
        d[lista[i]*(-1)]+=1
b=int(input())
if b>0:
    print(d[b+100])
else:
    print(d[b*(-1)])