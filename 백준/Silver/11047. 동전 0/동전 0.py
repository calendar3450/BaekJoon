a,b=map(int,input().split())
d=[]
cnt=0
for _ in range(a):
    i=int(input())
    d.append(i)
for o in range(a-1,-1,-1):
    while b>=d[o]:
        c=b//d[o]
        cnt=cnt+c
        b=b%d[o]
print(cnt)