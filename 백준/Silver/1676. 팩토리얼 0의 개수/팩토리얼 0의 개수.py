fac=1
ans=0
n=int(input())
for i in range(3,n+1):
    fac*=i
a=list(str(fac))
a.reverse()
for j in range(len(a)):
    if a[j]=='0':
        ans+=1
    else:
        break
print(ans)