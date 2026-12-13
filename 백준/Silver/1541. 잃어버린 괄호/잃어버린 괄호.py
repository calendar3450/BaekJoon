a=list(input().split('-'))

each=[]
for i in a:
    cnt=0
    d=i.split('+')
    for j in d:
        cnt+=int(j)
    each.append(cnt)
n=each[0]
for i in range(1,len(each)):
    n-=each[i]
print(n)