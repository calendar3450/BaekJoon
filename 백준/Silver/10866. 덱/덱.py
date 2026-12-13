import sys
a=int(sys.stdin.readline())
d=[]
for i in range(a):
    com=sys.stdin.readline()
    comList=list(com.split())
    if comList[0]=='push_front':
        d.insert(0,comList[1])
    elif comList[0]=='push_back':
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
    elif comList[0]=='pop_front':
        if len(d)==0:
            print(-1)
        else:
            print(d[0])
            d.pop(0)
    else:
        if len(d)==0:
            print(-1)
        else:
            print(d[-1])
            d.pop()