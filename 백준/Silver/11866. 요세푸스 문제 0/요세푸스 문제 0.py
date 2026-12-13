m,n=map(int,input().split())
d=[i+1 for i in range(m)]
result=[]
j=n-1
result.append(d[j])
d.pop(j)
for i in range(m-1):
    j+=n-1
    if j>len(d)-1:
        j%=len(d)
        result.append(d[j])
        d.pop(j)
    else:
        result.append(d[j])
        d.pop(j)
        
if m==1:
    print("<1>")
else:
    for i in range(m):
        if i==0:
            print('<{}'.format(result[i]),end=', ')
        elif i==m-1:
            print('{}>'.format(result[i]),end='')
        else:
            print(result[i],end=', ')