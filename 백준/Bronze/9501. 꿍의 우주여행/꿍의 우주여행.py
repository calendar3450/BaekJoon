a= int(input())
for _ in range(a):
    i,o=map(int,input().split())
    count=0
    for _ in range(i):
        speed,fuel,rate=map(float,input().split())
        hour=fuel/rate 
        distance= speed * hour
        if o<=distance:
            count +=1
    print(count)