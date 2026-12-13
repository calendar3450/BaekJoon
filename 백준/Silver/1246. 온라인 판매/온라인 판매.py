n,m=map(int,input().split())
d=[]
result=[]
for i in range(m):
    d.append(int(input()))
d.sort()
for i in range(m):
    if n>m:
        result.append([d[i]*(m-i),d[i]])
    elif m-i>n:
        result.append([d[i]*(n),d[i]])
    else:
        result.append([d[i]*(m-i),d[i]])
result.sort(reverse=True)
print(result[0][1],result[0][0])