import sys
a=int(sys.stdin.readline())
d=[]
for i in range(a):
    com=sys.stdin.readline()
    comList=list(com.split())
    if comList[0]=='push':
        d.append(comList[1])
    elif comList[0]=='size':
        print(len(d))
    elif comList[0]=='empty':
        if len(d)==0:
            print(1)
        else:
            print(0)
    elif comList[0] =='front':
        if len(d)==0:
            print(-1)
        else:
            print(d[0])
    elif comList[0]=='back':
        if len(d)==0:
            print(-1)
        else:
            print(d[-1])
    else:
        if len(d)==0:
            print(-1)
        else:
            print(d[0])
            d.pop(0)