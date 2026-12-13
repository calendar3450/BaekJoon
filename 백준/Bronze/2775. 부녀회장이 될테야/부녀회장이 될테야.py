a=int(input())
for _ in range(a):
    k=int(input())
    n=int(input())
    d=[[i for i in range(15)]]
    for i in range(1,k+1):
        p=0
        lista=[0]
        for j in range(1,n+1):
            p+=d[i-1][j]
            lista.append(p)
        d.append(lista)
    print(d[k][n])