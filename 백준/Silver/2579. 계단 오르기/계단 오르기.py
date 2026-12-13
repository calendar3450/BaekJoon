n=int(input())
dp=[0]*301
s=[]
for i in range(n):
    s.append(int(input()))
if n==1:
    print(s[0])
elif n==2:
    print(sum(s))
else:
    dp[0]=s[0]
    dp[1]=s[1]+s[0]
    dp[2]=max(s[0]+s[2],s[1]+s[2])
    for i in range(3,n):
        dp[i]=max(s[i]+s[i-1]+dp[i-3],s[i]+dp[i-2])
    print(dp[n-1])