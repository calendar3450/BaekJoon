d=[]
ax,ay,bx,by,cx,cy=map(int,input().split())

d.append(round(((ax-bx)**2+(ay-by)**2)**0.5,9))
d.append(round(((cx-bx)**2+(cy-by)**2)**0.5,9))
d.append(round(((ax-cx)**2+(ay-cy)**2)**0.5,9))
d.sort()
Max=(d[2]+d[1])*2
Min=(d[0]+d[1])*2
if (ax-bx)*(ay-cy)==(ay-by)*(ax-cx):
    print(-1)
else:
    print(Max-Min)