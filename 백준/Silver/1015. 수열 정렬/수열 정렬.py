a=int(input())
d=list(map(int,input().split()))
result={}
for i,a in enumerate(sorted(d)):
    if a in result:
        if type(result[a]) is int:
            result[a] = [result[a], i]

        else:
            result[a].append(i)
    else:
        result[a] = i
for a in d:
    if type(result[a]) is list:
        print(result[a].pop(0), end=' ')
    else:
        print(result[a], end=' ')