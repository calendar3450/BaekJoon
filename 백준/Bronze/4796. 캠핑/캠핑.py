l,p,v=map(int,input().split())
i=1
while l!=0 and p!=0 and v!=0:
    res=0
    if v%p<l:
        print(f"Case {i}: {(v//p)*l+v%p}")
    else:
        a=0
        while v>0:
            if a%2==0:
                v-=l
                res+=l
            else:
                v-=p-l
            a+=1
        print(f"Case {i}: {res}")
    i+=1
    l,p,v=map(int,input().split())