a= int(input())
d=[]
e=[]
for i in range(a):
    d.append(int(input()))
d.sort()
for o in range(a):
    c=d[a-(o+1)]*(o+1)
    e.append(c)
print(max(e))
    