d=[-1]*26
S=input()
for i in range(len(S)):
    if d[ord(S[i])%97]<0:
        d[ord(S[i])%97]=i
for i in range(len(d)):
    print(d[i],end=' ')