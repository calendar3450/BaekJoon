i =int(input())
a=i//10
b=i%10
cnt=cy=x=0
if i==0:
    print(1)
else:
    while i!=x:
        cy=a+b
        if cy>=10:
            cy=cy%10
        x=cy+(10*b)
        cnt +=1
        a=x//10
        b=x%10
    print(cnt)