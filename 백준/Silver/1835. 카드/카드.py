from collections import deque
n = int(input())
queue = deque()
result = []

for i in range(n,0,-1):
    queue.appendleft(i)
    queue.rotate(i)
    
print(*queue)
