a,b,c=map(int,input().split())
while(a>b or b>c or a>c):
    tpa=tpb=tpc=0
    if(a>=b):
        tpa=a
        a=b
        b=tpa
    if(b>=c):
        tpb=b
        b=c
        c=tpb
    if(a>=c):
        tpc=c
        a=c
        c=tpa
print(b)