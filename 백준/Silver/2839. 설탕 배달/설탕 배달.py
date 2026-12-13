cnt = 0
a = int(input())

while True:
    if a%5 == 0:
        cnt += a//5
        break
    else:
        a-=3
        cnt+=1
    if a<0:
        print(-1)
        break
if a>=0:
    print(cnt)