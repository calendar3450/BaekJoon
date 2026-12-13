import sys

input = sys.stdin.readline

n = int(input())
result = [int(input()) for _ in range(n)]

result.sort(reverse=True)

print('\n'.join(map(str, result)))