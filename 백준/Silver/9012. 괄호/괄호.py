a=int(input())
for i in range(a):
    count=0
    d=list(input())
    while len(d)!=0:
        if d[0]==')' or d[len(d)-1]=='(':
            print('NO')
            break
        elif d[0]=='(':
            d.pop(0)
            d.remove(')')
    if len(d)==0:
        print('YES')