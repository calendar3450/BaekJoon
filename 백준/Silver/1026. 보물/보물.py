a=int(input())
a_list=list(map(int,input().split()))
b_list=list(map(int,input().split()))
a_list.sort()
b_list.sort()
result=0
for i in range(a):
    result=result+(a_list[i]*b_list[a-i-1])
print(result)