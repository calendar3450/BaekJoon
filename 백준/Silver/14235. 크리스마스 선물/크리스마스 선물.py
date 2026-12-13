import heapq

n = int(input())
heap = []

for i in range(n):
    a_list=list(map(int,input().split()))
    if a_list[0] == 0:
        if not heap:
            print(-1)
        else:
            print(-heapq.heappop(heap))
    else:
        for i in range(1,len(a_list)):
            heapq.heappush(heap,-a_list[i])