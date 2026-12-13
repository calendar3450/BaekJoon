a=int(input())

han=0
for i in range(1,a+1):
    if i<=99:
        han+=1
    else:
        d=list(map(int,str(i)))
        if d[0]-d[1]==d[1]-d[2]:
            han+=1
print(han)