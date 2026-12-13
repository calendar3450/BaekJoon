n=int(input())
i=list(map(int,input().split()))
i.sort()
print(i[0], i[n-1])