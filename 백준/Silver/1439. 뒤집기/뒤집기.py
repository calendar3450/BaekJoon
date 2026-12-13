a=input()
cnt0=0
cnt1=0

if a[0]=='1':
    cnt0+=1
else:
    cnt1+=1
for i in range(len(a)-1):
    if a[i] !=a[i+1]:
        if a[i+1]=='1':
            cnt0+=1
        else:
            cnt1+=1
print(min(cnt0,cnt1))