a=int(input())
res = 0
for _ in range(a):
    b=input()
    nop=0
    for i in range(len(b)-1):
        if b[i] != b[i+1]:
            d=b[i+1:]
            if d.count(b[i])>0:
                nop+=1
    if nop ==0:
        res+=1
print(res)