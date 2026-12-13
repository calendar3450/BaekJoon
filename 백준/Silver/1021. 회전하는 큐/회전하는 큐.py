from collections import deque 

n,k = map(int, input().split())
list_t=deque(i+1 for i in range(n))
list_c = list(map(int,input().split()))

cur_pos = 0
ans = 0
tmp_count = 0

for x in list_c:
    idx = list_t.index(x)

    if idx <= len(list_t) //2:
        list_t.rotate(-idx)
        ans+=idx
    else:
        r = len(list_t) - idx
        list_t.rotate(r)
        ans+=r

    list_t.popleft()


print(ans)
