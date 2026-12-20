"""EH98. Finite normalization, Gaussian cube and translated grid diagnostics."""
from fractions import Fraction as F
from math import exp, log, sqrt, pi
from itertools import product

# Finite analogue of the two likelihoods at distinct seams.
nu = [.35,.15,.15,.35]
a = [[1.7,.3],[.2,1.8]]
states = list(product(range(2),repeat=2))
ref = [1.4,.6]
F2 = [sum(w*a[i][g]*a[j][g] for w,(i,j) in zip(nu,states)) for g in range(2)]
# The first trial used anticorrelated endpoints, which violate the
# reflected positivity premise. Keep it as a failure control.
adverse = [.15,.35,.35,.15]
bad = sum(sqrt(sum(w*a[i][g]*a[j][g] for w,(i,j) in zip(adverse,states)))
          for g in range(2))/2
assert bad < 1
print("anticorrelated control has negative log cost %.9g" % (2*log(bad)))
Z = sum(map(sqrt,F2))/2
q = [sqrt(x)/(2*Z) for x in F2]
I = 2*log(Z)
K = sum(v*log(2*v/r) for v,r in zip(q,ref))
J = lhs = cubic = 0.
for w,(i,j) in zip(nu,states):
    for g in range(2):
        z = a[i][g]*a[j][g]
        p = q[g]*w*z/F2[g]
        J += p*log(z/F2[g])
        lhs += p*log(z/ref[g]**2)
        cubic += w*a[i][g]**3/(2*ref[g]**2)
assert abs(lhs-J-I-2*K) < 1e-13 and I>0 and J>0
assert .5*J+1.5*I+2*K < log(cubic)
assert abs(lhs-J-I-K) > 1e-3
print("finite tilt I %.9g J %.9g K %.9g" % (I,J,K))

# Independent one-dimensional quadrature before taking four coordinates.
def phi(x, m, v):
    return exp(-(x-m)**2/(2*v))/sqrt(2*pi*v)
u = .75
for h in (1.,1.5,4.):
    val = 1.
    for shift in (.2,-.1,0.,.6):
        val *= sum(phi(i/100,u*shift,u)**3/phi(i/100,0,u*h)**2
                   for i in range(-1200,1201))/100
    expected = (h**3/(3*h-2))**2*exp(3*u*.41/(3*h-2))
    assert abs(val/expected-1) < 1e-11
    assert abs(val/((h**2/(2*h-1))**2*exp(u*.41/(2*h-1)))-1) > .01
    print("Gaussian cubic h",h,"ratio %.12g" % (val/expected))

# Count all 1D origin shifts including partial top cells.
# Cross sections in the other directions multiply counts by s^2.
for s in (8,10,14,16,18):
    v = [j*j+1 for j in range(s)]
    costs = {}
    for offset in range(s):
        bins = {}
        for j in range(s-1):
            r = 1 << (j ^ (j+1)).bit_length()
            assert j//r==(j+1)//r and j//(r//2)!=(j+1)//(r//2)
            bins.setdefault(r,[]).append(j)
            # A translated list of possibly repeated occurrences in a filling.
            costs[r] = costs.get(r,0)+sum(v[(j+offset+i//2)%s] for i in range(r*r))
        assert sum(map(len,bins.values()))==s-1
        for r,edges in bins.items():
            assert len(edges)*r <= 2*s
    for r,total in costs.items():
        assert F(total,s)==F(len(bins[r])*r*r*sum(v),s)
        assert F(total*r*r,s) <= 2*r**3*sum(v)
print("all dyadic offsets incl. partial cells agree; wrap kept separately")
