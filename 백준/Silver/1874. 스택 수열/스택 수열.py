n = int(input())
best= 0
list_a = [int(input()) for _ in range(n)]
list_b = []
result= []

i = 1

for a in list_a:
    while i<=a:
        list_b.append(i)
        result.append('+')
        i +=1

    if list_b and list_b[-1] == a:
        list_b.pop()
        result.append('-')
    else:
        print('NO')
        break
else:
    print("\n".join(result))
