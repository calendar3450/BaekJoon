n=int(input())
d=[]
result=0

for i in range(n):
    b=int(input())
    d.append(b)
if n==1:
    print(0)
else:
    candidate1=d[0]
    d.pop(0)
    while True:
        if candidate1<=max(d):
            result+=1
            d[d.index(max(d))]-=1
            candidate1+=1
        else:
            break
    print(result)