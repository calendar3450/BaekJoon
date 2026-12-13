import sys
input = sys.stdin.readline

n = int(input())
dic = {}
ans = 0

for _ in range(n):
    a = input().rstrip()
    if a not in dic and a != "ENTER":
        ans +=1
        dic[a] = 1
    elif a == "ENTER":
        dic = {}

print(ans)
