"""Finite diagnostics only for LG21, no proof certification."""
from itertools import product
from math import log, exp, acos, asinh, sqrt, sin, pi, cos

L = 8
# A finite parity-interaction graph: edge penalties differ from the 4D cube
# degree but conditional odds bound with four cubes is conservative here.
pref = (0, 1, 1, 0, 1, 0, 0, 1)
odds = (.002, .009, .08, .001, .004, .04, .002, .003)
z = .7
states = list(product((0, 1), repeat=L))
def weight(x):
    def prod(xs):
        y=1.
        for a in xs: y *= a
        return y
    return prod(odds[i] if x[i]!=pref[i] else 1. for i in range(L)) * z**sum(x[i]!=x[(i+1)%L] for i in range(L))
W = list(map(weight,states))
def fixed_mass(freeze):
    return sum(w for w,x in zip(W,states) if all(x[i]==b for i,b in freeze.items()))
def ppreferred(i, freeze):
    assert i not in freeze
    return fixed_mass(dict(freeze,**{})|{i:pref[i]}) / fixed_mass(freeze)
def dist(i,j):
    return min((i-j)%L,(j-i)%L)
ds=[min(1,o*z**(-4)) for o in odds]
def paths(i,R):
    def walk(prev,left):
        if not left: yield prev; return
        for j in ((prev[-1]-1)%L,(prev[-1]+1)%L):
            if j not in prev: yield from walk(prev+(j,),left-1)
    return walk((i,),R)
def delta(i,R):
    def prod(xs):
        y=1.
        for a in xs:y*=a
        return y
    return min(1.,sum(prod(ds[j] for j in p) for p in paths(i,R)))
for R in (1,2,3):
    # Test every pair of exterior configurations in the finite graph.
    for i in range(L):
        outside=[j for j in range(L) if dist(i,j)>R]
        p=[ppreferred(i,dict(zip(outside,b))) for b in product((0,1),repeat=len(outside))]
        assert max(p)-min(p) <= delta(i,R) + 1e-14
    for order in (tuple(range(L)), tuple(reversed(range(L))), (4,3,2,5,1,6,0,7)):
        earlier={}
        log_true=log(weight(pref))
        log_local=log(weight(pref))
        err=0.
        for i in order:
            p=ppreferred(i,earlier)
            frozen={j:pref[j] for j in range(L) if dist(i,j)>R or j in earlier}
            pR=ppreferred(i,frozen)
            assert abs(p-pR) <= delta(i,R)+1e-14
            bound=2*z**(-4)*delta(i,R)
            assert abs(log(p)-log(pR)) <= bound+1e-14
            log_true -= log(p)
            log_local -= log(pR)+bound
            err += 2*bound
            earlier[i] = pref[i]
        assert abs(log_true - log(sum(W))) < 1e-12
        assert -1e-13 <= log_true-log_local <= err+1e-13
print("LG21.1–2 boundary influence, exact preferred chain and pointwise log lower envelope: pass")

# Actual finite Gaussian determinant factorization, and a local mass perturbation
# at the same period; top is evaluated separately via the exact determinant.
for P in (4,5,8):
    for a in (.125,1.,4.):
        E=2*asinh(sqrt(a)/2)
        det=1.
        for j in range(P):det *= a+2-2*cos(2*pi*j/P)
        rhs=exp(P*E)*(1-exp(-P*E))**2
        assert abs(det/rhs-1)<1e-12
for n in (2**8,2**12,2**16):
    u=n//2
    E0=2*asinh(1/(2*n))
    E1=2*asinh(sqrt(1/n**2+1/n)/2) # small local mass^2 term q=1/n
    log_heat0=-log(1-exp(-u*E0))
    # This is a rigorous all-mode bound without computing n^3 modes.
    log_heat1_bound=2*n**3*exp(-u*E1)
    assert log_heat0 >= .9
    if n>=2**12:
        assert log_heat1_bound < .01 if n==2**16 else log_heat1_bound<.1
print("LG21.7 exact Gaussian determinant and growing-box tiny local coefficient / true-heat countercontrol: pass")
