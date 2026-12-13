a,b,c,d,e= map(int,input().split())
i=1
while True:
    if i%a==0 and i%b==0 and i%c==0:
        break
    elif i%a==0 and i%b==0 and i%d==0:
        break
    elif i%a==0 and i%b==0 and i%e==0:
        break
    elif i%a==0 and i%c==0 and i%d==0:
        break
    elif i%a==0 and i%c==0 and i%e==0:
        break
    elif i%a==0 and i%d==0 and i%e==0:
        break
    elif i%b==0 and i%c==0 and i%d==0:
        break
    elif i%b==0 and i%c==0 and i%e==0:
        break
    elif i%b==0 and i%d==0 and i%e==0:
        break
    elif i%c==0 and i%d==0 and i%e==0:
        break
    else:
        i+=1
print(i)