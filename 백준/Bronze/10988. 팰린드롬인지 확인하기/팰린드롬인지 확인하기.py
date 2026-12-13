n=input()
n_reverse = '' 
for char in n:
    n_reverse=char+n_reverse
if n_reverse==n:
    print(1)
else:
    print(0)