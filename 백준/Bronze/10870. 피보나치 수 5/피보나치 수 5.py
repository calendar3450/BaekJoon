import sys
a=int(sys.stdin.readline())

a1=1
a0=0

if a==0:
    print(0)
elif a==1 or a==2:
    print(1)
else:
    for i in range(1,a):
        a2=a1
        a1=a1+a0
        a0=a2
    print(a1)
