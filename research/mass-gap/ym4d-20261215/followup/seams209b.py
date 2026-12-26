"""Exact paired-product, centering, sign and volume controls. Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import prod

bits = tuple(product((0, 1), repeat=3))
indices = tuple(range(3))
sets = tuple(frozenset(i for i in indices if b[i]) for b in bits)
bad = frozenset((0, 2))

def bit(p, x):
    return p if x else 1-p

def prob(i, t, z):
    return Q(1 + i + t + (4 if z else 0), 10)

def prior(i, z):
    return bit(Q(i+1, 5), z)

def local(i,t,z,x):
    return bit(prob(i,t,z),x)

def mu(i,x,y):
    return sum(prior(i,z)*local(i,0,z,x)*local(i,1,z,y) for z in (0,1))

def nu(i,x,y):
    return prod(sum(prior(i,z)*local(i,t,z,b) for z in (0,1))
                for t,b in enumerate((x,y)))

def f(x):
    a,b,c=x
    return 1+2*a-b+c+5*a*c-3*a*b*c

def g(x):
    a,b,c=x
    return 2-5*a+b+2*c+7*a*c+4*a*b*c

def q(F,S,z,t,x):
    return sum(F(y)*prod(((int(x[i]==y[i])-local(i,t,z[i],y[i]))
                          if i in S else local(i,t,z[i],y[i])) for i in indices)
               for y in bits)

def density(z,t,x):
    return prod(local(i,t,z[i],x[i]) for i in indices)

def mass(z):
    return prod(prior(i,z[i]) for i in indices)

pairs = tuple(product(bits,bits))
def term(S,x,y):
    return prod((mu(i,x[i],y[i])-nu(i,x[i],y[i])) if i in S
                else mu(i,x[i],y[i]) for i in indices)

def signed(S):
    return 1 if len(S)%2 else -1

choices = [S for S in sets if S and S<=bad]
delta=0
for x,y in pairs:
    d=term(frozenset(),x,y)-prod((nu if i in bad else mu)(i,x[i],y[i])
                                  for i in indices)
    assert d == sum(signed(S)*term(S,x,y) for S in choices)
    delta+=f(x)*g(y)*d

direct={S:sum(f(x)*g(y)*term(S,x,y) for x,y in pairs) for S in choices}
assert sum(signed(S)*direct[S] for S in choices)==delta
assert sum(direct.values())!=delta
assert sum(direct[S] for S in choices if len(S)==1)!=delta
for z in bits:
    for t,F in enumerate((f,g)):
        assert sum(density(z,t,x)*F(x)**2 for x in bits)==sum(
            density(z,t,x)*q(F,S,z,t,x)**2 for S in sets for x in bits)
for S in choices:
    val=Q(0)
    for z in bits:
        a={x:q(f,S,z,0,x) for x in bits}
        b={y:q(g,S,z,1,y) for y in bits}
        for x,y in pairs:
            weight=prod((mu(i,x[i],y[i])-nu(i,x[i],y[i])) if i in S
                        else local(i,0,z[i],x[i])*local(i,1,z[i],y[i])
                        for i in indices)
            val+=mass(z)*weight*a[x]*b[y]
    assert val==direct[S]
# A static copied bit is reconstructed exactly. A moving one can look static.
for m in (4,16,64):
    assert (1-Q(1,m*m))**m >= 1-Q(1,m)
    assert (1-Q(1,m))**m < Q(1,2)
print('paired expansion and local orthogonality passed, signed correction', delta)
