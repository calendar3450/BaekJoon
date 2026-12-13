d=[]

for _ in range(9):
    i=int(input())
    d.append(i)
print(max(d))
for i in range(9):
    if max(d)==d[i]:
        print(i+1)
        break
    else:
        pass