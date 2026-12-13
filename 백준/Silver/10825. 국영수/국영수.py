n=int(input())
res=[]
for _ in range(n):
    d = list(map(str,input().split()))
    res.append(d)
res.sort(key = lambda x : ((-int(x[1]), int(x[2]), -int(x[3]),x[0])))
for i in range(len(res)):
    print(res[i][0])