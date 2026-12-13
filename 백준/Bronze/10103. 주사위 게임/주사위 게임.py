n =int(input())
c=d=100
for i in range(n):
    a,b=map(int,input().split())
    if a>b:
        d=d-a
    elif a<b:
        c=c-b
print(c)
print(d)
    