N, M = map(int, input().split())
original = []
count = []

for _ in range(N):
    original.append(input())

for a in range(N-7):
    for b in range(M-7):
        indexW = 0
        indexB = 0
        for i in range(a, a+8):
            for j in range(b, b+8):
                if (i+j) % 2 == 0:
                    if original[i][j] != 'W':
                        indexW += 1
                    if original[i][j] != 'B':
                        indexB += 1
                else:
                    if original[i][j] != 'B':
                        indexW += 1
                    if original[i][j] != 'W':
                        indexB += 1
        count.append(min(indexW, indexB))

print(min(count))