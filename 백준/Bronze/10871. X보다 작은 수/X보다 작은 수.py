a,b=map(int,input().split())
a_list=list(map(int,input().split()))
b_list=[]
for i in range(a):
    if a_list[i]<b:
        b_list.append(str(a_list[i]))

print(" ".join(b_list))