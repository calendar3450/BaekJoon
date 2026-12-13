A= list(str(input()))
count=0

for a in range(len(A)):
    if a==0:
        count+=10
    else:
        if A[a] != A[a-1]:
            count+=10
        elif a==len(A) and A[a-1]==A[a]:
            count+=10
        else:
            count+=5
print(count)