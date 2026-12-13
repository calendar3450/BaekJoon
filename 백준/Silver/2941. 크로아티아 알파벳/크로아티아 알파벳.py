n=input()
if 'c=' in n:
    n=n.replace('c=','s')
if 'c-' in n:
    n=n.replace('c-','s')
if 'dz=' in n:
    n=n.replace('dz=','s')
if 'd-' in n:
    n=n.replace('d-','s')
if 'lj' in n:
    n=n.replace('lj','s')
if 'nj' in n:
    n=n.replace('nj','s')
if 's=' in n:
    n=n.replace('s=','s')
if 'z=' in n:
    n=n.replace('z=','s')
print(len(n))