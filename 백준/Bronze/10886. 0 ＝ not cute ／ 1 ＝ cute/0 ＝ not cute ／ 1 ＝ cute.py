case=int(input())
a=b=0
for i in range(case):
    n=int(input())
    if(n==0):
        a+=1
    else:
        b+=1
if a>b:
    print('Junhee is not cute!')
else:
    print('Junhee is cute!')