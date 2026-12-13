from collections import Counter
n=int(input())
d=[]
tmp=[]
for i in range(n):
    a=input()
    d.append(a)
d.sort()
cnt = Counter(d)
res=cnt.most_common(1)
print(res[0][0])