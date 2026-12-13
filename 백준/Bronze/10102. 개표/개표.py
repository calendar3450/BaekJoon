i=int(input())
countA=countB=0

A = list(str(input()))

for a in A:
    if a=="A":
        countA+=1
    else:
        countB+=1
if countA>countB:
    print("A")
elif countB>countA:
    print("B")
else:
    print("Tie")