d=list(map(int,input().split()))

while d[1]!=0 and d[0]!=0 and d[2]!=0:
    d.sort()
    if (d[0]**2)+(d[1]**2)==d[2]**2:
        print('right')
    else:
        print('wrong')
    d=list(map(int,input().split()))