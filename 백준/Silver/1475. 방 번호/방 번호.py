a=input()
res=0
d=[0]*10
for i in a:
    d[int(i)]+=1
if (d[6]+d[9])%2 == 0:
    d[6] = (d[6] + d[9])//2
    d[9] = 0
else:
    d[6] = (d[6] + d[9])//2 +1 
    d[9] = 0
res = max(d)
print(res)