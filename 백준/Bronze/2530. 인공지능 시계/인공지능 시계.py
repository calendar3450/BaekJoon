H,M,S=map(int,input().split())
Sa=int(input())

S=S+(Sa%60)
Sa=Sa//60
M=M+(Sa%60)
Sa=Sa//60
H=H+(Sa%24)


if S>=60:
    M+=1
    S-=60
    
if M>=60:
    H+=1
    M-=60

if H>=24:
    H-=24

print(H, M, S)