from math import gcd

def lcm(x,y):
    return x*y//gcd(x,y)

case=int(input())
for _ in range(case):
    x,y=map(int,input().split())
    print(lcm(x,y))
