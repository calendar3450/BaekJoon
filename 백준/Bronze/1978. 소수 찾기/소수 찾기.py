a=int(input())
d=list(map(int,input().split()))
total=0
for i in range(a):
    pri=0
    if d[i]==1:
        continue
    for j in range(2,d[i]):
        if d[i]%j==0:
            continue
        else:
            pri+=1
    if pri==d[i]-2:
        total+=1
print(total)