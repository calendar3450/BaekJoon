a=int(input())
group=[]
for i in range(a):
    d=list(map(int,input().split()))
    group.append(d)
for i in range(len(group)):
    result=0
    j=0
    while j<len(group):
        if group[i][0]<group[j][0] and group[i][1]<group[j][1]:
            result+=1
            j+=1
        else:
            j+=1
    group[i].append(result+1)
for i in range(len(group)):
    print(group[i][2],end=' ')