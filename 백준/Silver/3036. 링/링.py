import math
a=int(input())
d=list(map(int,input().split()))
for i in range(1,a):
    print('{}/{}'.format(d[0]//math.gcd(d[0],d[i]),d[i]//math.gcd(d[0],d[i])))