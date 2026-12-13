n=int(input())
a=b=c=0
if n%10 != 0:
    print("-1")
else:
    while n!=0 :
        if n>=300:
            a+=1
            n-=300
        elif n>=60:
            b+=1
            n-=60
        else:
            c+=1
            n-=10
    print(a,b,c)