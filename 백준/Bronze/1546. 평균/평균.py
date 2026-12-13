n=int(input())
d=list(map(int,input().split()))
M=max(d)
d.sort
for i in range(len(d)):
    d[i]=(d[i]/M)*100
print(sum(d)/len(d))