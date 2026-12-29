"""RS267. Exact trace and spectral counterchecks with implicit tail counts."""
from fractions import Fraction as Q
from sympy import Matrix, diag, eye

# Rotate a selected subspace so the filter mixes retained and omitted levels.
# Check the min-max envelopes without assuming a diagonal compressed matrix.
D = diag(1, Q(2,3), Q(1,29))
F = Matrix([[3,0,4],[0,3,0],[0,0,0]])/5
E = F.T*F
assert (eye(3)-E).is_positive_semidefinite
a, eta = Q(9,25), Q(1,29)
out = F*D*F.T
pairs = zip(sorted(D.eigenvals(), reverse=True), sorted(out.eigenvals(), reverse=True))
assert len(out.eigenvals()) == 3
assert all(a*x-eta <= y <= a*x+eta for x,y in pairs)
assert out.trace() != a*D.trace()   # the band alone gives no trace identity
assert (out[0,0]-a) == Q(16,25)*eta

for n in (4, 20, 1000):
    a, t = Q(1,4), Q(1,n)
    weights = [(1,1,a), (n*n//2,t,2*a), (n*n//2,t,0)]
    Z = sum(k*x for k,x,e in weights)
    transformed = sum(k*x*e for k,x,e in weights)
    P = sum(k*x*x for k,x,e in weights)/Z**2
    selected = sum(k*(x*e)**2 for k,x,e in weights)/transformed**2
    assert transformed == a*Z and Z-1 == n
    assert selected == Q(3,2)*P
    assert a+n*n*t*2*a != transformed
print("RS267 spectral envelope, discarded trace and purity perturbations passed")
