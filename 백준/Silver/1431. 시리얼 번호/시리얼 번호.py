a=int(input())
arr=[]
for i in range(a):
    arr.append(input())
def numberSum(x) :
    total=0
    for j in x:
        if j.isdigit():
            total+=int(j)
    return total
arr.sort(key = lambda x:(len(x),numberSum(x),x))
for i in arr:
    print(i)