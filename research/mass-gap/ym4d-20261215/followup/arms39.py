"""Finite controls for the initial rays and parity estimate, in root coordinates."""
from fractions import Fraction as Q
from itertools import product

def first_run(site):
    return max(site).bit_length()-1

def ray_counts(x, m, ell):
    corner = [0]*4
    counts = [0]*4
    for k in range(m.bit_length()-2,-1,-1):
        for i in range(4):
            if not x[i] & (1 << k): continue
            if sum(corner)==corner[i]:
                counts[i] += max(0, min(2*ell, corner[i]+(1<<k))-max(ell,corner[i]))
            corner[i]+=1<<k
    assert tuple(corner)==x
    return counts

m, ell = 128, 4
sites = list(product([32,33,47,63,64,65,80,94,95],repeat=4))
directions = set()
for x in sites:
    assert 1<<first_run(x) >= 2*ell
    counts=ray_counts(x,m,ell)
    assert sorted(counts)==[0,0,0,ell]
    directions.add(counts.index(ell))
assert len(directions)==4
assert sum(ray_counts((1,2,3,1),m,ell))==0  # the margin matters
print("four-dimensional paths",len(sites),"used axes",sorted(directions))

# Simultaneous half turns cancel any vector, but not its squared norm.
rotations = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
v=(4,3,-2)
out=[tuple(s*x for s,x in zip(r,v)) for r in rotations]
assert tuple(map(sum,zip(*out)))==(0,0,0)
assert sum(sum(x*x for x in y) for y in out)==116
print("mean vector zero, squared length",29)

# Convolution with (1-t)^3, followed by a small-density example.
def a(j): return (2*j+1)**2 if j>=0 else 0
coefs=[a(j)-3*a(j-1)+3*a(j-2)-a(j-3) for j in range(20)]
assert coefs==[1,6,1]+[0]*17
S=lambda t:(1+6*t+t*t)/(1-t)**3
t=Q(1,1024)
assert 0<S(t*t)**4-1<(S(t)**4-1)**2<1
print("numerator",coefs[:3],"Plancherel fourth-power price",
      format(float((S(t*t)**4-1)**2),".7g"))
assert Q(4*4**4,3**2)==Q(1024,9)
assert Q(4**2,3)*t**2 < S(t*t)**4-1
print("direct spherical coefficient", Q(4*4**4,3**2))
