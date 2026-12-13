n,l,w,h=map(int,input().split())
Volume=l*w*h
s,e=0,min(l,w,h)

for _ in range(100000):
    mid = (s+e)/2
    count = (l // mid) * (w // mid) * (h // mid)
    if count >=n:
        s = mid
    else:
        e = mid
        
print("%.10f" %(e))