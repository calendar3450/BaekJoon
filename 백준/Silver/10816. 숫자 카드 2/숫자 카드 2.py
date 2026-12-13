n=int(input())
N=list(map(int,input().split()))
a=int(input())
M=list(map(int,input().split()))
hashs = {}
for n in N:
    if n in hashs:
        hashs[n] += 1
    else:
        hashs[n] = 1

print(' '.join(str(hashs[m]) if m in hashs else '0' for m in M))