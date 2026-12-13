n, total = map(int,input().split())
d = []
dp = [0] *(total+1)
dp[0] = 1

for i in range(n):
    d.append(int(input()))

for c in d:
    for j in range(c,total+1):
        dp[j] += dp[j-c]

print(dp[total])
