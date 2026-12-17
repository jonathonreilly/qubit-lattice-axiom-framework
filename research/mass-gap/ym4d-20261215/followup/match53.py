"""Finite controls for MA53. Exact arithmetic only, no Wilson samples."""
from fractions import Fraction as Q
from itertools import product


def along(v, x):
    m = Q(sum(i*j for i,j in zip(v,x)), sum(i*i for i in v))
    return tuple(m*i for i in v)


roots = ((1,1,0,0), (1,-1,0,0), (0,0,1,1), (0,0,1,-1))
cross = (1,0,-1,0)


def admissible(v, lattice_basis):
    return all(all(y.denominator == 1 for y in along(v, x)) and
               sum(along(v,x)) % 2 == 0 for x in lattice_basis)


def paired(x):
    return (x[0]-x[1]) % 2 == (x[2]-x[3]) % 2 == 0


assert all(paired(along(v, x)) for x, v in product(roots, repeat=2))
assert not all(paired(along(cross,x)) for x in roots)
d4 = (*roots[:2], roots[2], cross)
assert not admissible(roots[1], d4)
eye = [[int(i==j) for i in range(4)] for j in range(4)]
tr = sum(along(cross, along(roots[1], x))[i] for i,x in enumerate(eye))
assert tr.denominator > 1
print("paired cuts work, cross-cut obstructed, product trace",tr)

# Rational points on the circle. Norm of the raw filter multiplier.
def cosine(t):
    return (1-t*t)/(1+t*t)


def chord(c, r):
    return 1+r*r-2*r*c


def gain(c, d, r):
    return chord(d,r)/chord(c,r)


C = [cosine(Q(j,7)) for j in range(-8,9)]
bad = []
for t,x,r in product(C,C,[Q(1,2),Q(5,6)]):
    assert gain(t,x,r)*gain(x,t,r) == 1
    # Deliberately mismatch the radius in the reflected denominator.
    bad.append(gain(t,x,r)*gain(x,t,r/2))
assert max(bad)>1
print("swapped gain cancels, mismatched maximum",max(bad))

# Saturate the lattice cone with x=exp(-E)=1/2.
# sin^2(p/2)= (1-x)^2/(4x).  A slightly slower decay must be detected.
z=Q(1,2)
c=1-(1-z)**2/(2*z)
def test_gain(x,r):
    return x*chord(c,r)/(1-r*x)**2


assert test_gain(z,1)==1
assert test_gain(z,Q(99,100))<1<test_gain(Q(51,100),Q(99,100))
print("slower branch squared gain",test_gain(Q(51,100),Q(99,100)))

# A fixed unit increment after wait w, fast amplitude one, second amplitude 2^-12.
def retention(w, slow):
    a=Q(1,2)**(2*w)
    b=Q(1,2)**24*slow**(2*w)
    return (a/4+b*slow**2)/(a+b)


assert retention(0,Q(1))<Q(1,3)<retention(24,Q(1))
assert retention(24,Q(1))>Q(99,100)
assert retention(24,Q(3,4))<=Q(9,16)
print("static squared retention, waits 0 and 24",retention(0,Q(1)),retention(24,Q(1)))

# BA53. H has no gap for the continuous measure E=|p|, dp e^(-|p|)/2,
# even though all bands |p|>=delta contract after every wait.
# Laplace integration gives squared return 1/(1+2w).
for w in (1, 10, 1000):
    r=Q(1+2*w,3+2*w)
    assert 0 < r < 1
    # The unit band has a further factor e^-2 < 1/4.
    assert r/4 < Q(1,4)
assert r > Q(999,1000)
print("full gapless return ratio after wait 1000", r)
