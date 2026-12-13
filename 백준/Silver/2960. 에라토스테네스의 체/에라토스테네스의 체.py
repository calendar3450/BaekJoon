a,b=map(int,input().split())
d=[True]*(a+1)
cnt=0
for i in range(2,a+1):
    if cnt==b:
        break
    for j in range(i,a+1,i):
        if d[j]:
            d[j]=False
            cnt+=1
        if cnt==b:
            print(j)
            break