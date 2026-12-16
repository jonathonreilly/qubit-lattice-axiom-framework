"""Finite checks for the winding elimination and pressure budgets."""
from itertools import product
from fractions import Fraction as Q
from math import prod, exp, log, pi


def triangular(sizes):
    """Recurse with final coordinate as time."""
    d = len(sizes)
    if d == 1:
        return {((k,),0) for k in range(sizes[0]-1)}, set()
    transverse, P = sizes[:-1], sizes[-1]
    tree0, faces0 = triangular(transverse)
    tree = {(p+(0,), e) for p,e in tree0}
    faces = {(p+(0,), e,t) for p,e,t in faces0}
    for p in product(*(range(n) for n in transverse)):
        for k in range(P-1):
            tree.add((p+(k,), d-1))
            for e in range(d-1):
                faces.add((p+(k,), e, d-1))
    for p,e in tree0:
        faces.add((p+(P-1,), e,d-1))
    return tree,faces


def check(sizes):
    d=len(sizes)
    V=prod(sizes)
    tree, faces = triangular(sizes)
    assert len(tree)==V-1
    assert len(faces)==(d-1)*(V-1)
    free=[(x,e) for x in product(*(range(n) for n in sizes))
          for e in range(d) if (x,e) not in tree]
    index={a:k for k,a in enumerate(free)}

    def move(x,e):
        return tuple((a+(i==e))%n for i,(a,n) in enumerate(zip(x,sizes)))

    rows={}
    for x,e,t in faces:
        r=0
        for link in ((x,e),(x,t),(move(x,e),t),(move(x,t),e)):
            if link in index:
                r^=1<<index[link]
        while r and r.bit_length() in rows:
            r^=rows[r.bit_length()]
        assert r
        rows[r.bit_length()]=r
    # Distinct winding seeds complete the basis modulo 2.
    for i,n in enumerate(sizes):
        x=tuple(n-1 if j==i else 0 for j in range(d))
        r=1<<index[(x,i)]
        while r and r.bit_length() in rows:
            r^=rows[r.bit_length()]
        assert r
        rows[r.bit_length()]=r
    assert len(rows)==len(free)

# Check rectangular and periodic cases, including all four dimensions.
for sizes in ((4,5),(3,4,5),(3,4,5,6),(4,4,4,4)):
    check(sizes)
print("selected face and winding bit ranks passed")

for k in range(8,60,2):
    h=Q(1,2**k)
    # Each dyadic radial annulus [r,2r] has r^3 volume for the
    # maximal vector, and a parallel/perpendicular cylinder for
    # each other vector with volume proportional to h^2/r.
    al=[]
    for j in range(2,k//2-1):
        r=Q(1,2**j)
        assert 4*h<=r*r
        al.append(r**3*(r*(h/r)**2)**3)
    assert sum(al)==len(al)*h**6
    assert len(al)==k//2-3
print("critical dyadic logarithm passed")

for V in (4**4,4*5*6*7,1024):
    assert Q(3,2)*(3*V-3)+3==Q(9,2)*V-Q(3,2)
for n in (64,128,256,512):
    # Nearest nonzero mode; retain a neutral two-quantum reading.
    assert exp(-4*pi/1000)>0.98
    # Compare a crude volume count bound on log heat of massless
    # oscillators with exact count on a finite shell cube.
    value=0.0
    for k in range(1,n//2+1):
        shell=(2*k+1)**3-(2*k-1)**3
        value+=shell*(-log(1-exp(-8*pi*k/n)))
    assert value<=n**3
print("normalization and massless shell controls passed")
