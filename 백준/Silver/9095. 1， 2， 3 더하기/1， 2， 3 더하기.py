a=int(input())
arr=[0]*11
d=[0,1,2,3,6,11,20,37,68,125]
arr[1]=1
arr[2]=2

def fibo(n):
    global arr
    if n==1:
        return arr[1]
    elif n==2:
        return arr[2]
    else:
        arr[n]=fibo(n-1)+d[n-1]
        return arr[n]
for i in range(a):
    n=int(input())
    fibo(n)
    print(arr[n])
    