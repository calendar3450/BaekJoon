a,b=map(int,input().split())
row=[0]*a
column=[0]*b
res=0
for i in range(a):
    n=input()
    for j in range(len(n)):
        if n[j]=='X':
            column[j]=1
            row[i]=1
print(max(row.count(0),column.count(0)))