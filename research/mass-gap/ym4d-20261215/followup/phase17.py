"""Elementary finite projection and rounding checks for phase17."""
from fractions import Fraction as Q
from math import factorial, isqrt


def unit(t):
    j=1
    while factorial(j+1)<=isqrt(t):
        j+=1
    d=factorial(j)
    return t//d*d,j


for t in (100,999,10000,10**6,10**9):
    tp,j=unit(t)
    assert t-tp<=isqrt(t)
    for h in range(1,j+1):
        a=Q(tp,h)
        assert a.denominator==1
        assert 7*a-3*a==Q(4*tp,h)
print('exact group translations at increasing denominator sets')


def twisted_difference(e, k=4):
    # On a finite cyclic translation this represents (I-U)^k.
    v=list(e)
    for _ in range(k):
        v=[v[i]-v[(i-1)%len(v)] for i in range(len(v))]
    return v


for N in (2,3,5,9,10):
    v=[Q(1)]+[Q(0)]*(N-1)
    assert any(twisted_difference(v))
    assert sum(twisted_difference(v))==0
    assert twisted_difference([Q(1)]*N)==[Q(0)]*N
print('constant kernel and translation difference controls')

# Direct sum of two stationary signs with same unit vector in each phase,
# and the positive reversible centered time mode of eigenvalue r_z.
phase_weights=[Q(1,3),Q(2,3)]
r=[Q(1,2),Q(3,4)]
v=[(Q(2),Q(1,2)),(Q(-1),Q(3,4))]
w=[Q(1)-r0**4 for r0 in r]
norm2=sum(weight*(a*a+x*x) for weight,(a,x) in zip(phase_weights,v))
invariant_norm2=sum(weight*a*a for weight,(a,x) in zip(phase_weights,v))
vac_overlap2=sum(weight*a for weight,(a,x) in zip(phase_weights,v))**2
assert invariant_norm2>vac_overlap2
diff_norm2=sum(weight*(f*x)**2 for weight,f,(_,x) in zip(phase_weights,w,v))
assert diff_norm2>0
for r0,(a,x) in zip(r,v):
    for n in (1,8,64):
        lhs=sum(a*a+x*x*r0**j for j in range(n))/n
        rhs=a*a+x*x*(1-r0**n)/(n*(1-r0))
        assert lhs==rhs and lhs>=a*a
print('unconditioned invariant multiplicity, phase Cesaro limit, and nontrivial difference')
