"""Small exact TC45 diagnostics. No field simulation."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

def test(r, length, changes):
    q = max(i for i in range(1,r+1) if i**4<=r**3)
    counts = [Counter() for _ in range(4)]
    fine = [set() for _ in range(4)]
    starts = list(product(range(r), repeat=3))
    active = 0
    for (x,y,z), k in zip(starts,changes,strict=True):
        if k is None:
            continue
        active += 1
        t=k//length
        labels=(t+x,t-x,t+y,t+z)
        a,b,c,d=labels
        assert ((a-b)//2,c-(a+b)//2,d-(a+b)//2)==(x,y,z)
        for i,coord in enumerate((x,-x,y,z)):
            counts[i][labels[i]] += 1
            fine[i].update(k+length*coord+j*(-1 if i==1 else 1)
                           for j in range(length))
    X=Q(0)
    for table,levels in zip(counts,fine):
        assert length*len(table)<=5*len(levels)
        for number in table.values():
            w=Q(number,r**3)
            hit=1-(1-w)**q
            assert 2*hit>=min(q*w,1)
            X+=hit
    assert q*Q(active,r**3)<=4*X
    return X

total=0
for assignment in product((None,0,3),repeat=8):
    test(2,2,assignment)
    total+=1
print('two-cube assignments',total)
for r in (4,9,16):
    test(r,3,[None if x+y<z else 3*(r-1-x)+(z%3)
              for x,y,z in product(range(r),repeat=3)])
    X=test(r,3,[0]*r**3)
    assert X>4
    print('common change, side',r,'mean distinct labels > 4, repeated start = 4')
ell=Q(1,5)
qexp=(1-ell)*Q(3,4)
assert ell+qexp==1-ell==Q(4,5)
alpha=(ell+qexp)/4
assert alpha/(1+alpha)==Q(1,6)
print('spectral power',alpha,'short exponent',alpha/(1+alpha))
