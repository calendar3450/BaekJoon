result=0
a1,a2,a3=map(int,input().split())
if (a1== a2 and a2==a3):
    result=+10000+(a2*1000)
elif (a1==a2):
    result =+ 1000+(a1*100)
elif(a2==a3):
    result =+ 1000+(a2*100)
elif(a3==a1):
    result =+ 1000+(a1*100)
else:
    if(a1>a2 and a1>a3):
        result=result+(a1*100)
    elif(a2>a1 and a2>a3):
        result=result+(a2*100)
    elif(a3>a1 and a3>a2):
        result=result+(a3*100)
print(result)