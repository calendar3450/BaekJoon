a,b=map(int,input().split())
d1=[]
d6=[]
total=0
for i in range(b):
    c,d=map(int,input().split())
    d6.append(c)
    d1.append(d)
while True:
    if a<=0:
        break
    elif min(d6)>6*min(d1):
        total+=a*min(d1)
        a=0
    elif a>=6 or a*min(d1)>min(d6):
        if a>=6:
            total+=(a//6)*min(d6)
            a=a%6
        else:
            total+=min(d6)
            a=0
    else:
        total+=a*min(d1)
        a=0
print(total)