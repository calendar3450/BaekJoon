num=set(range(1,10001))
naturalNum =set()
for i in range(1,10001):
    tmp=i
    for j in str(i):
        tmp+=int(j)
    naturalNum.add(tmp)
d=sorted(num-naturalNum)

for a in d:
    print(a)