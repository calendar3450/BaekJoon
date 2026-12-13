d=[]
for i in range(10):
    a=int(input())
    i=a%42
    d.append(i)
d=list(set(d))
print(len(d))