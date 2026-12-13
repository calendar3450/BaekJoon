a=int(input())
d=[]
for i in range(a):
    b=int(input())
    if b==0:
        d.pop()
    else:
        d.append(b)
print(sum(d))