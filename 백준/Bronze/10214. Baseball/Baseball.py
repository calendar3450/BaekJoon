n =int(input())
c=d=0
for i in range(n*9):
    a,b=map(int,input().split())
    c=c+a
    d=d+b
    if i%9==8:
        if c>d: 
            print("Yonsei")
        elif d>c:
            print("Korea")
        else:
            print("Draw")
