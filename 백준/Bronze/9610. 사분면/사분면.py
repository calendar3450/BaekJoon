n=int(input())
count1=count2=count3=count4=axis=0

for i in range(n):
    a,b= map(int,input().split())
    if a>0 and b>0:
        count1+=1
    elif a<0 and b>0:
        count2 +=1
    elif a<0 and b<0:
        count3 +=1
    elif a>0 and b<0:
        count4+=1
    elif a==0 or b==0:
        axis+=1
print("Q1: "+str(count1))
print("Q2: "+str(count2))
print("Q3: "+str(count3))
print("Q4: "+str(count4))
print("AXIS: "+str(axis))