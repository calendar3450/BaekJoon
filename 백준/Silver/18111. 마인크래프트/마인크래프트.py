import sys
n,m,inven=map(int,input().split())
land=[list(map(int,sys.stdin.readline().split())) for _ in range(n)]
maxH=max(map(max,land))
minH=min(map(min,land))
answer=99999999999
curHeight=0
for i in range(minH,maxH+1):
    maX=0
    miN=0
    for j in range(n):
        for k in range(m):
            if land[j][k]<i:
                miN+=i-land[j][k]
            else:
                maX+=land[j][k]-i
    inventory=inven+maX
    if inventory< miN:
        continue
    time=2*maX+miN
    if time<=answer:
        answer=time
        curHeight=i
print(answer,curHeight)