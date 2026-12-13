a=int(input())
arra=list(map(int,input().split()))
b=int(input())
arrb=list(map(int,input().split()))
arra.sort()

def search(array, target,start,end):
    while start<=end:
        mid = (start +end) //2
        if array[mid] ==target:
            return mid
        elif array[mid] >target:
            end = mid -1
        else:
            start= mid +1
    return None

for i in arrb:
    result = search(arra,i,0,a-1)
    if result == None:
        print(0)
    else:
        print(1)