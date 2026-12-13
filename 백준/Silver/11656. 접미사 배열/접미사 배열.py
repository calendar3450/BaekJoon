a=input()
d=[]
for i in range(len(a)):
    d.append(a[i:])
d.sort()
for j in d:
    print(j)