a= int(input())
d=[]
for i in range(a):
    arr=list(map(int,input().split()))
    d.append(arr)
for j in range(1,len(d)):
    d[j][0]=min(d[j-1][1],d[j-1][2])+d[j][0]
    d[j][1]=min(d[j-1][0],d[j-1][2])+d[j][1]
    d[j][2]=min(d[j-1][1],d[j-1][0])+d[j][2]
print(min(d[a-1][0],d[a-1][1],d[a-1][2]))