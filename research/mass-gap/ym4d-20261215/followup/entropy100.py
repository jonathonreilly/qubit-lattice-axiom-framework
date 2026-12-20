"""Exact small controls for the row transfer, conditional variance and cycle powers."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, diag, Rational as R


def var(p, f):
    return sum(a*x*x for a,x in zip(p,f))-sum(a*x for a,x in zip(p,f))**2

if not __debug__:
    raise RuntimeError("assertions required")

L = Matrix([[2, 1, 4], [1, 5, 3]])
T, P = L*L.T, L.T*L
for B in (6,8,10):
    d = B//2
    C = L.T*T**(d-1)*L
    assert C == P**d and (C*C).trace() == (T**B).trace()
    for i,j in product(range(3), repeat=2):
        # Opposite pairs and their adjacent labels, summed via the two cuts.
        joint = sum((P**(d-1))[i,a]*P[a,j]*P[j,b]*(P**(d-1))[b,i]
                    for a,b in product(range(3),repeat=2))
        assert joint == C[i,j]**2
    assert sum(C) != (T**B).trace()

# Two strictly positive observation laws with a hidden common label.
# Their one-dimensional means are conditionally almost constant at zero overlap.
for n in (2,4,16,256,4096):
    a = F(1,n)
    p,q = [a,1-a],[1-a,a]
    f = [-1,1]
    alpha = sum(min(x,y) for x,y in zip(p,q))
    marginal = [(x+y)/2 for x,y in zip(p,q)]
    local = (var(p,f)+var(q,f))/2
    assert alpha == 2*a and var(marginal,f) <= (1+2/alpha)*local
    if n >= 16:
        assert var(marginal,f) > 4*local
    # The square root of rho for two mixtures of the two reversed unit columns.
    # Use amplitudes proportional to (1,n) and (n,1).
    r = R(n,1+n*n)
    rho = Matrix([[R(1,2),r],[r,R(1,2)]])
    # eigenvalues (n+1)^2 / (2+2n^2) and (n-1)^2 / (2+2n^2)
    A = Matrix([[n,1],[1,n]])
    assert A*A/(2+2*n*n) == rho
    M = diag(1,-1)
    assert ((A*M-M*A).T*(A*M-M*A)).trace()/(2+2*n*n) == R(4,1+n*n)
    for powers in (2,3,4,5):
        assert (rho**powers).trace() == (R((n+1)**2,2+2*n*n)**powers+
                                         R((n-1)**2,2+2*n*n)**powers)
print("Three exact transfer cycles and all opposite-pair factorizations passed.")
print("Five mixtures passed the overlap and commutator controls through powers 2 to 5.")
print("Uniform variance comparison without overlap cost failed for n >= 16.")
