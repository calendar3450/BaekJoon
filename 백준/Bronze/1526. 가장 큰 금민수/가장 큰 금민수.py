a=int(input())
for i in range(a,0,-1):
    d=list(str(i))
    if '1' in d or '2' in d or '3' in d or'5' in d or'6' in d or'8' in d or'9' in d or'0' in d:
        pass
    else:
        print(i)
        break