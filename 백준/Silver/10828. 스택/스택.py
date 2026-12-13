import sys
def input(): return sys.stdin.readline().rstrip()
a=int(input())
d=[]
for i in range(a):
    comm= input()
    if comm=='top':
        if len(d)==0:
            print(-1)
        else:
            print(d[-1])
    elif comm=='size':
        print(len(d))
    elif comm=='empty':
        if len(d)==0:
            print(1)
        else:
            print(0)
    elif comm=='pop':
        if len(d)==0:
            print(-1)
        else:
            print(d[-1])
            d.pop()
    else:
        b=''
        for j in range(5,len(comm)):
            b+=comm[j]
        d.append(int(b))