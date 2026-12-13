n = int(input())

for _ in range(n):
    x1, y1, r1, x2, y2, r2 = map(int, input().split())

    dx = x1- x2
    dy = y1 - y2
    diffx = dx**2 +dy**2
    sumR = r1 + r2
    diffR = abs(r1 - r2)
    sumR2 = sumR**2
    diffR2 = diffR**2


    if x1 == x2 and y1 == y2:
        if r1 == r2:
            print(-1)
        else:
            print(0)
        continue

    if diffx > sumR2:
        print(0)

    elif diffx == sumR2:
        print(1)
    elif diffR2 < diffx < sumR2:
        print(2)

    elif diffx == diffR2:
        print(1)
    else:
        print(0)

    