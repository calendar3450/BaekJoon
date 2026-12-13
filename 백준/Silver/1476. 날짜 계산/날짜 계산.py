e,s,m=map(int,input().split())
res=1
while True:
    tempE=res%15
    tempS=res%28
    tempM=res%19
    if tempE==0:
        tempE=15
    if tempS==0:
        tempS=28
    if tempM==0:
        tempM=19
    if tempE==e and tempS==s and tempM==m:
        print(res)
        break
    else:
        res+=1