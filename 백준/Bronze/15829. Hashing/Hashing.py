a=int(input())
b=input()
d=list(map(str,b))
hashSum=0
cnt=0
for i in d:
    hashSum+=(ord(i)-96)*(31**cnt)
    cnt+=1
if hashSum>=1234567891:
    print(hashSum%1234567891)
else:
    print(hashSum)