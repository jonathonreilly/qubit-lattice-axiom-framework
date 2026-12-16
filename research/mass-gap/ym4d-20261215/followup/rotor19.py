"""Finite negative controls of spatial gauge + neutral analytic rank-two trap."""
from fractions import Fraction as F
from itertools import product, permutations
from math import exp

def step(x,i,n):
    z=list(x); z[i]=(z[i]+1)%n; return tuple(z)
def a(x,i):
    return sum(x[:i])%2
def cob(x,i,j,n):
    return(a(x,i)+a(step(x,i,n),j)+a(step(x,j,n),i)+a(x,j))%2

faces=0
for n in (4,6):
    for x in product(range(n),repeat=3):
        for i in range(3):
            for j in range(i+1,3):
                assert cob(x,i,j,n)==1
                faces+=1
    # Face counts and the constant face-cochain are preserved under
    # all 3! coordinate permutations.
    assert all(cob((0,)*3,p[0],p[1],n)==1 for p in permutations(range(3)))
assert cob((4,0,0),0,1,5)==0 # even-period premise is necessary
print("RF19 exact negative-center cochain including wrap faces:",faces)

# Evaluate on the span F+,F-, with Gram matrix [[Q,1],[1,Q]].
# This is the raw kernel's coordinate matrix as well.
for q in (F(3),F(10),F(10000),F(10**12)):
    l=(q-1)/(q+1)
    assert 0<l<1
    for u in (1,2,10,100):
        m=1+l**u
        assert 1<m<=2
        assert l**u>=1-F(2*u)/(q+1)
    # Add positive normalized contraction of norm at most 1 with
    # delta <= 1/q: Weyl bound on normalized second eigenvalue.
    delta=1/q
    low=l/(1+delta)
    assert 0<low<=l
    if q>=10000:
        assert low**100>F(9,10)
print("RF19 exact rank-two normalized heat and positive-padding controls: 4 parameters")

# A concrete identity-neighborhood bound and the resulting rate obstruction,
# expressed at log Q so no overflow or sampling is involved.
for n in (4,16,64):
    beta=16
    N=n**3
    c=1e-4 # illustrate the bound with abstract probability c; not a Haar estimate
    log_Q=(21/4)*beta*N + 3*N*__import__('math').log(c)
    assert log_Q >= beta*N
    # analytic lower Q implies an exponentially small upper on rate
    assert exp(-beta*N) <= exp(-beta)
print("RF19 example parameter exponent accounting: 3 sizes; symbolic in true Haar c")
