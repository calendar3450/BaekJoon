a=int(input())
d=[]
for i in range(a):
    m=list(map(int,input().split()))
    d.append(m)
d.sort(key = lambda x : (x[1], x[0]))
for j in range(len(d)):
    print(d[j][0],d[j][1])