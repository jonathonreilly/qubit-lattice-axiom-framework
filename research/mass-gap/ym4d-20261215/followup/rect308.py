"""RA308 finite controls. Exhaustive finite pressure and information calculations."""
from itertools import product
from fractions import Fraction as Q
from math import prod, log, gcd

def tile_counts():
    # q filled transverse axes in a parent. Count the k-1 predecessors
    # once per added copy, dividing by all k child sign counts.
    for n,k,b in product((1, 7, 31), (1, 2, 9, 64), (8, 36)):
        price = Q(0)
        for q in range(3):
            sides = [8*b*k]*q+[8*b]*(3-q)
            volume = prod(sides)
            cut = Q(3*volume,2*(2*b)**3)
            assert cut == 96*k**q
            price += Q(k-1,k)*cut/(n**3*k**q)
        assert price == Q(288*(k-1),k*n**3)
        assert 2*price <= Q(576,n**3)
    # An isotropic rectangle at the first cut would inflate its bound.
    assert Q(3*(8*9)**3,2*2**3) > 288

def information():
    # Literal enumeration of two signs through an ordinary reversible row.
    # Compare the complete Markov record and the coarsened last sign.
    K=((Q(4,5),Q(1,5)),(Q(1,5),Q(4,5)))
    for b in range(1,4):
        paths = {}
        for x in product(range(2), repeat=3*b+1):
            paths[x] = prod(K[i][j] for i,j in zip(x,x[1:]))/2
        def table(before,after):
            d={}
            for x,p in paths.items():
                z=before(x),after(x)
                d[z]=d.get(z,0)+p
            return d
        d=table(lambda x:x[:b+1],lambda x:x[2*b:])
        def mi(d):
            m,n={},{}
            for (i,j),v in d.items():
                m[i]=m.get(i,0)+v
                n[j]=n.get(j,0)+v
            assert sum(m.values())==sum(n.values())==1
            return sum(float(v)*log(v/(m[i]*n[j])) for (i,j),v in d.items())
        u=mi(d)
        a=Q(3,5)**b
        expected=float((1+a)/2)*log(1+a)+float((1-a)/2)*log(1-a)
        assert abs(u-expected)<1e-12
        assert 0<u<log(1+a*a)
        if b==3:
            assert u>log(1+a**4) # counting twice the actual empty separation fails

def pressure():
    # Four independent families of axial binary chains on the same torus.
    # A chain of length n has unnormalized trace 5**n + 3**n.
    # The transverse families are stationary factors for the time transfer.
    z=Q(3,5)
    a=4
    for sides in product((4,8),repeat=3):
        V=prod(sides)
        torus=prod((1+z**t)**(V*a//t) for t in (a,)+sides)
        heat=(1+z**a)**V
        perron=prod((1+z**t)**(V//t) for t in sides)
        cube=(1+z**a)**(4*a**3)
        assert torus==heat*perron**a
        # Charge 3b when a=2b. Compare powers exactly after clearing 2a**3.
        g=gcd(a**3,3*V)
        assert (heat**2*perron**(3*a))**(a**3//g)<=cube**(3*V//g)
        if sides==(a,a,a):
            assert heat*perron**(3*a//2)>cube # dropping the 3/2 fails

def power():
    # Early subcubic saving and compact test vs later same-side upper.
    delta,gamma=Q(2),Q(1,11)
    assert delta < 3 and delta > 1+gamma and Q(1,2) < 1
    # The upper must be strict below the spectral endpoint.
    assert 3-delta-Q(9,10)>0 and 3-delta-Q(11,10)<0
    # Number of modes makes a growing early cost in a massless shell.
    for r in (4,8,12):
        count=sum(1 for j in product(range(-r,r+1),repeat=3) if any(j))
        assert count==(2*r+1)**3-1 and count>=8*r**3

if __name__ == '__main__':
    tile_counts()
    information()
    pressure()
    power()
    print('RA308 finite controls passed')
