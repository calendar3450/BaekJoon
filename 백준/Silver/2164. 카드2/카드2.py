from collections import deque

a=int(input())
d=deque([i for i in range(1,a+1)])
while len(d)!=1:
    d.popleft()
    b=d[0]
    d.popleft()
    d.append(b)
print(d[0])