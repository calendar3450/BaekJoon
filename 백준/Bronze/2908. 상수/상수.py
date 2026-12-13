d=list(map(int,input().split()))
b=[]

for i in range(2):
    c=''
    ls = list(str(int(d[i])))
    for i in (ls):
        c=i+c
    b.append(int(c))
print(max(b))