d=list(input())
d.sort(reverse=True)
sum=0
for i in d:
    sum+=int(i)
if '0' not in d or sum%3!=0 :
       print(-1)
else:
    print(int(''.join(map(str, d))))