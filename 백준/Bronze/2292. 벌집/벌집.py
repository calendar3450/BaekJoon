n = int(input())
ans = 1
step = 6
i =1

if n == 1:
    print(ans)
    
else:
    while i<n:
        i+=step
        step +=6
        ans +=1
    print(ans)