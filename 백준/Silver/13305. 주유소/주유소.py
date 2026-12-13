a= int(input())
dist=list(map(int,input().split()))
city=list(map(int,input().split()))
total=0
m=city[0]
for i in range(a-1):
    if city[i]<m:
        m=city[i]
    total+=m*dist[i]
print(total)