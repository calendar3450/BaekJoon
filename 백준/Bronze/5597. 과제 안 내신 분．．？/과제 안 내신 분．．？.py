d=[False]*31
for i in range(28):
    a=int(input())
    d[a]=True

for i in range(1,31):
    if d[i] !=True:
        print(i)