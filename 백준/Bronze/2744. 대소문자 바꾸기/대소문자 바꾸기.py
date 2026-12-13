a=input()
d=''
for i in a:
    if i.isupper():
        i=i.lower()
        d+=i
    else:
        i=i.upper()
        d+=i
print(d)