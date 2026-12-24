"""(1405): random branches over GF(2). Queries are asked only when the coordinate varies (as in the text)."""
import random,math
rng=random.Random(7)
def rk(rows):
    piv={};r=0
    for x in rows:
        while x:
            h=x.bit_length()-1
            if h in piv: x^=piv[h]
            else: piv[h]=x;r+=1;break
    return r
worst=0;n=0;viol=0
for _ in range(60000):
    m=rng.randint(1,5);X=rng.randint(1,6)
    bits=[rng.randint(0,3) for _ in range(m)]
    off=[sum(bits[:i]) for i in range(m+1)]
    # row[c] over all bits: mark coordinate c as a linear form in the bits
    dens=rng.random()
    M=[0]*X
    for c in range(X):
        for b in range(off[m]):
            if rng.random()<dens: M[c]|=1<<b
    asked=[];q=[0]*(m+1)
    for i in range(1,m):   # after object i (1-based)
        mask=(1<<off[i])-1
        for c in rng.sample(range(X),rng.randint(0,X)):
            row=M[c]&mask
            if rk(asked+[row])>rk(asked): asked.append(row);q[i]+=1
    R=rk(asked+M)
    r=[0]*(m+2)
    for i in range(1,m+1):
        mask=((1<<off[m])-1)^((1<<off[i-1])-1)
        r[i]=rk([z&mask for z in M])
        if R<r[i]+sum(q[1:i]): viol+=1
    s=sorted([rng.uniform(.5,1) for _ in range(m-1)],reverse=True)+[.5]
    lg=0
    for i in range(1,m): lg-=q[i]*math.log(2*s[i-1])
    for i in range(1,m+1): lg+=(r[i]-r[i+1])*math.log(s[i-1])
    ratio=math.exp(-R*math.log(2)-lg); worst=max(worst,ratio); n+=1
    if ratio>1+1e-9: viol+=1
print('branches',n,'violations',viol,'largest probability/bound',worst)
