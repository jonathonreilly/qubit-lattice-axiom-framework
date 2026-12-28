"""Finite controls for RA252b. No Wilson ensemble is sampled."""
from fractions import Fraction as Q
from itertools import product
from math import asin, exp, floor, log, sinh, sin

def neighbor_check():
    slots = ((0, 7, 9, 24), (2, 5, 10, 33), (-5, 0, 8), (1, 6, 7, 20))
    sites = list(product(*slots))
    for subset in (sites, sites[1::2], sites[3::7], sites[5::17]):
        v = {z: 1+sum(a*a for a in z)%19 for z in subset}
        axis = [sorted({z[j] for z in subset}) for j in range(4)]
        positions = {z:tuple(axis[j].index(x) for j,x in enumerate(z)) for z in subset}
        def neighbors(x,y):
            return all(abs(a-b)<=1 for a,b in zip(positions[x],positions[y]))
        charged = 0
        near = 0
        for x in subset:
            degree = 0
            for y in subset:
                cost = v[x]*v[y]
                if neighbors(x,y):
                    near += cost
                    degree += 1
                    continue
                # Count intermediate witnesses without using rank differences.
                n = sum(1 for j in range(4) for q in axis[j] if min(x[j],y[j])<q<max(x[j],y[j]))
                assert n>0
                charged += n*cost
            assert degree<=81
        almost = 81*sum(a*a for a in v.values())
        assert near<=almost and sum(v.values())**2<=almost+charged
    # Axis 0 alone accounts for the only witness.
    x,y,z = (0,2,-5,1), (7,2,-5,1), (24,2,-5,1)
    assert x[0]<y[0]<z[0] and not any(x[i]<y[i]<z[i] for i in range(1,4))

def exponents():
    # Compare powers on D, write theta=1 to check homogeneity.
    theta = Q(1)
    eta = 16*theta
    for alpha in (theta/2,theta/8,theta/100):
        n = alpha/10
        J = alpha/20
        assert 2*4*n-alpha < 0
        assert 4*n-eta/4 < 0 and J < n
        # The original grid error would no longer go to zero at this size.
        assert 2*4*(alpha/8)-alpha == 0
    assert 3*eta/8-theta>theta/2
    assert (1-Q(3,8))*theta>theta/2

def cone_check():
    for m,t,b in product((512,4096),(Q(1,4),Q(1),Q(7,2)),(Q(1,16),Q(3,4),Q(4))):
        d0 = int(t*m)
        d = int(b*m)
        for r in range(1,23):
            K = 1+floor(Q(r*d0,2*d))
            for j in range(1,17):
                E = j/(16*r*float(t))
                q = 2*asin(sinh(E/(2*m)))
                assert m*q<=2*E
                if K>1:
                    assert K*d*q<=2
                    val = (sin(K*d*q/2)/sin(d*q/2))**2/K
                    assert val>=0.4*K
    for J in (2,16,100,1024):
        for y in (Q(1),Q(199,100),Q(217,53),Q(25130,17)):
            n = min(J,floor(y))
            assert 16*sum(r**3 for r in range(1,n+1))>=min(y,J)**4

def post_wait():
    for J in (4, 8, 16, 64, 256, 1024, 4096):
        e = Q(1,J**2)
        weight = Q(1,J**4)
        assert weight*min(e**(-4),J**4) == 1
        assert J*weight*min(e**(-4),J**4) == J
        m = 1024
        t = (floor(4*m*log(J))+1)/m
        slow = float(weight)*exp(-2*t*float(e))
        fast = float(1-weight)*exp(-2*t)
        p = slow+fast
        assert 0.45 < p*J**4 < 1.01
        assert slow/p > 1-3*float(weight)
        assert (1+J)**4*(float(weight)*exp(-2/J)+exp(-2*J))<3

def scalar_check():
    # Dyadic mass-squared measure and translated cubes of the second integral.
    for n in (1,7,64):
        masses = [Q(1,2**i) for i in range(1,n+1)]
        assert sum(x**3/x**2 for x in masses)==1-Q(1,2**n)
        assert sum(x**2/x**2 for x in masses)==n
    # Integer grid of subcell midpoints, scaled by six to use exact integers.
    all_sites = set()
    for r in (1,2,3):
        for x in product((-1,0,1),repeat=3):
            for y in product((1,3,5),repeat=4):
                site = (6*r+y[0],)+tuple(6*x[j]-y[j+1] for j in range(3))
                assert site not in all_sites
                all_sites.add(site)
    assert len(all_sites)==3**8

if __name__ == '__main__':
    neighbor_check()
    exponents()
    cone_check()
    post_wait()
    scalar_check()
    print('RA252b: weighted neighbors, exponents, finite cone, normalization and scalar controls passed')
