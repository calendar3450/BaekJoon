import sys

a = int(sys.stdin.readline())
count = [0]*10001
for i in range(a):
    b=int(sys.stdin.readline())
    count[b]+=1
for i in range(len(count)):
    if count[i] != 0:
        for j in range(count[i]):
            print(i)