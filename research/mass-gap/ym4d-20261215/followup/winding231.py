"""Python 3, standard library. WC231 algebra and geometry controls."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial

b = Q(151, 100)
pl, ph = Q(314159, 100000), Q(314160, 100000)
sh = Q(173206, 100000)
assert sh**2 > 3
def trig(x, odd, last):
    return sum((-1)**k*x**(2*k+odd)/factorial(2*k+odd)
               for k in range(last+1))

# The signs give upper cosine and lower sine.
lam_hi = trig(b, 0, 6)-1-2*trig(b/2, 1, 5)
assert lam_hi+3-Q(5,7) < -Q(1,50)
assert lam_hi+Q(3,2)+sh*(b-pl/3) < -Q(1,125)
assert 27*(b-pl/3)**2 < 6
assert trig(b, 0, 7) > 0 and b < pl/2 and 6*b < 4*pl
assert trig(b,0,7)-1-2*trig(b/2,1,6)+3 > 0  # no extension fails

# The Laurent variable x is exp(it/2). The eigenvector is (-i*x)^k.
# Store exact Gaussian integer coefficients, cancel the cos(t) diagonal.
def eigenrow(j, sign):
    poly = {}
    def add(degree, c):
        poly[degree] = poly.get(degree, 0)+c
    for k in range(4):
        if k != j:
            add(k + (2 if k < j else -2), (1j*sign)**k)
    for shift, c in [(0,1),(1,-1j),(-1,1j)]:
        add(j+shift, c*(1j*sign)**j)
    return all(c == 0 for c in poly.values())
assert all(eigenrow(j,-1) for j in range(4))
assert not all(eigenrow(j,1) for j in range(4))

def step(x, j):
    return tuple(a+(i==j) for i,a in enumerate(x))

def square(x,j,k):
    return {(x,j),(x,k),(step(x,j),k),(step(x,k),j)}

faces = [square(x,j,k) for x in product(range(-2,3),repeat=3)
         for j,k in combinations(range(3),2)]
center = square((0,0,0),0,1)
extra = set().union(*(f-center for f in faces if f & center
                      and all(u[2]==0 and j<2 for u,j in f)))
assert len(extra) == 12
for z in (1,-1):
    extra |= square((0,0,z),0,1)
assert len(extra) == 20
def mates(e, E):
    return sum(len(f & E - {e}) for f in faces if e in f)
assert all(mates(e,center)==1 and mates(e,extra)<=3 for e in extra)
assert all(mates(e,extra)==5 for e in center)
cube = {(x,j) for x in product(range(2),repeat=3)
        for j in range(3) if not x[j]}
assert sum(f<=cube for f in faces)==6
assert all(len(f&cube)<=1 for f in faces if not f<=cube)
assert all(sum(e in f and not f<=cube for f in faces)==2 for e in cube)

# Exact verification of the homogeneous quadratic mismatch identity by
# polarization on the five-dimensional zero-sum subspace.
for v in product((0,1),repeat=5):
    a = [Q(i) for i in v]+[-Q(sum(v))]
    h = [(x-a[j^1])/8+(x+a[j^1])/12 for j,x in enumerate(a)]
    cost = 0
    for f in range(6):
        j,k = [s for s in (0,2,4) if s//2 != f//2]
        u = [h[f]-h[g] for g in (j,k,j+1,k+1)]
        assert sum(u)==a[f]
        p = [2*sum(u[:l])+u[l]-l*a[f]/2 for l in range(4)]
        chi = [x-sum(p)/4 for x in p]
        assert 2*chi[0]==u[3]-u[1] and 2*chi[1]==u[0]-u[2]
        cost += sum(y*y for y in chi)
    assert cost==sum((a[j]-a[j+1])**2 for j in (0,2,4))/8
print("WC231 endpoint, polarization, winding and edge checks passed")
