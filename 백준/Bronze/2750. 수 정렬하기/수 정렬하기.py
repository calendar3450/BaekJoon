import sys
n= int(sys.stdin.readline())
a=[]

for i in range(n):
    b=int(sys.stdin.readline())
    a.append(b)
a.sort()
for o in range(n):
    print(a[o])