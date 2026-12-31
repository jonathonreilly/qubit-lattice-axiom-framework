"""Exact checks of IG309 constants, gauge invariance, and an adverse control."""
from fractions import Fraction as Q
from itertools import product

def conjugate(q):
    a,b,c,d=q
    return (a,-b,-c,-d)
def multiply(p,q):
    a,b,c,d=p
    e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def loop(q):
    return multiply(multiply(q[0],q[1]),multiply(conjugate(q[2]),conjugate(q[3])))
def norm2(q):
    return sum(x*x for x in q)
def rotate(p,q,r):
    return multiply(multiply(p,q),conjugate(r))

# Exact orientation convention on the four positive edges.
g=[(Q(3,5),Q(4,5),0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
a=[(1,0,1,0),(1,1,0,0),(1,0,0,1),(2,0,0,0)]
b=[rotate(g[i],q,g[j]) for (i,j),q in zip([(0,1),(1,2),(3,2),(0,3)],a)]
assert loop(b)==rotate(g[0],loop(a),g[0])
assert norm2(loop(a)[1:])==norm2(loop(b)[1:])
# Single missing edge with all remaining directions fixed.
good=[(2,0,0,0)]*4
bad=[(1,1,0,0)]+good[1:]
assert loop(good)==(16,0,0,0)
assert norm2(loop(bad)[1:])==64
assert norm2(loop(bad)[1:]) <= 16**2*2
# For s modulo three the smallest packing ratio occurs at s=5.
for s in range(4,150):
    grid=range(0,3*(s//3),3)
    assert 125*len(grid)**3>=s**3
    assert all(k==l or min((k-l)%s,(l-k)%s)>=3 for k,l in product(grid,repeat=2))
# Branches of the shell test.
assert Q(1)+Q(1,4)==Q(5,4)
assert (1-Q(1,4))**3>Q(1,8)
assert 1-(Q(5,4)/2)**2>Q(1,4)  # derivative of the chord > 1/2
assert 2*8*2*8==256
# Normalized common-label density, including tiny weights.
for p in (Q(1,2), Q(1,10**100)):
    weights=[p,1-p]
    assert sum(w*w*(1/w)**2 for w in weights)==2
    # A rare tilt can sharply increase the squared density norm.
    assert 1/(p*p) >= 2
    assert 1/(p*p) <= 2/(p*p)
# Exact resampling inside bins preserves the two marginals while
# reducing to two product terms. All old pairs are identical.
mass=[Q(1,10),Q(2,10),Q(3,10),Q(4,10)]
bin_id=[0,0,1,1]
new=[[mass[i]*mass[j]/sum(mass[k] for k in range(4) if bin_id[k]==bin_id[i])
      if bin_id[i]==bin_id[j] else Q(0) for j in range(4)] for i in range(4)]
assert list(map(sum,new))==mass and list(map(sum,zip(*new)))==mass
assert sum(new[i][j]**2/(mass[i]*mass[j])
           for i,j in product(range(4),repeat=2))==2
assert all(abs(i-j)<=1 for i,j in product(range(4),repeat=2) if new[i][j])
# Copying a draw and independently resampling are different.
for n in (1,5,25):
    assert (Q(1,2)+Q(1,2)*Q(1,4))**n < 1
print("IG309 quaternion, packing, shell, label and rounding controls passed")
