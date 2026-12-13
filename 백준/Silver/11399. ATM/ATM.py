n=int(input())
b=[]
s=0
a = list(map(int, input().split()))
a.sort()
for o in range(len(a)):
    s=s+a[o]
    b.append(s)
print(sum(b))