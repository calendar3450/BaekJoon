import sys
input = sys.stdin.readline

MOD = 1_000_000_007

n = int(input().strip())
a = list(map(int, input().split()))
a.sort()

# pow2[i] = 2^i % MOD
pow2 = [1] * n
for i in range(1, n):
    pow2[i] = (pow2[i-1] * 2) % MOD

ans = 0
for i, val in enumerate(a):
    as_max = pow2[i]                 # 2^i
    as_min = pow2[n-1-i]             # 2^(n-1-i)
    ans = (ans + val * (as_max - as_min)) % MOD

print(ans)
