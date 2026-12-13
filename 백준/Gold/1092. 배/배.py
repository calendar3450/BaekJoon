import sys
input = sys.stdin.readline

n = int(input())
crane = list(map(int,input().split()))
m = int(input())
box =list(map(int,input().split()))
crane.sort(reverse=True)
box.sort(reverse=True)

if box and crane[0] <box[0]:
    print(-1)
    sys.exit()

moved = [False] * m
pos = [0] * n
moved_count = 0
time = 0

while moved_count < m:
    for i in range(n):
        while pos[i] <m:
            if not moved[pos[i]] and crane[i] >= box[pos[i]]:
                moved[pos[i]] =True
                moved_count +=1
                pos[i] +=1
                break
            pos[i] +=1
    time +=1

print(time)
