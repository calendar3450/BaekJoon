from collections import Counter
a=int(input())
lista=[]
for i in range(a):
    b=int(input())
    lista.append(b)
lista.sort()
print(round((sum(lista)/len(lista))))
print(lista[len(lista)//2])
cnt=Counter(lista)
d=cnt.most_common()
if len(d)>1 and d[0][1]==d[1][1]:
    print(d[1][0])
else:
    print(d[0][0])
print(max(lista)-min(lista))