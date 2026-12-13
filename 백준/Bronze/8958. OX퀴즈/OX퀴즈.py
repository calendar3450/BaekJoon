n= int(input())
count=0
total=0
for i in range(n):
    a=list(str(input()))
    for o in a:
        if o=="O":
            count +=1
            total = count +total
        else :
            count=0
    print(total)
    total=0
    count=0
   