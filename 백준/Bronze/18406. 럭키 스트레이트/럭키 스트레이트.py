n=input()
total1=0
total2=0
for i in range((len(n)//2)):
    total1+=int(n[i])
    total2+=int(n[-1-(i)])
if total1==total2:
    print('LUCKY')
else:
    print('READY')