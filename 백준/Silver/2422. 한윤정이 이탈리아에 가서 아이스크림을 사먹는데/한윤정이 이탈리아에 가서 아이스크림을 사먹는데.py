n,m = map(int,input().split())
bad =[[False] *(n+1) for _ in range(n+1)]
result = 0

for i in range(m):
    a,b = map(int, input().split())
    bad[a][b] = True
    bad[b][a] = True

for j in range(1,n-1):
    for k in range(j+1,n):
        if bad[j][k]:
            continue
        for l in range(k+1,n+1):
            if bad[j][l] or bad[k][l]:
                continue
            result += 1

print(result)