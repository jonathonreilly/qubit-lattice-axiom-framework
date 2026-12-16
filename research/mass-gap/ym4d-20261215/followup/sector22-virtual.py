"""Finite check of the hard-end virtual syndrome coefficient, not proof certification."""
import itertools
import numpy as np
from scipy.linalg import eigh
# A ring of 6 dual vertices: boundaries of distinct single edges are distinct;
# two unequal edges never have zero boundary. Use four syndrome labels below.
for i,j in itertools.combinations(range(6),2):
    bi=(1<<i)^(1<<((i+1)%6)); bj=(1<<j)^(1<<((j+1)%6))
    assert bi!=bj and bi^bj!=0
# Model a true-zero, persistent wrong-label, and two separate defect sectors.
# B1 takes the s=0 Perron vector to orthogonal defect blocks; B2 has no same-s block.
r=1.0
base=np.diag([r,.2,.3,.4,.02]) # true zero two states, two s_f, wrong label
B1=np.zeros((5,5)); v=np.array([.13,.21])
B1[0,2:4]=v; B1[2:4,0]=v
B2=np.zeros((5,5)); B2[2,3]=B2[3,2]=.04
# One more mixed defect-to-defect transition to exercise the both-nonzero remainder.
B1[2,3]=B1[3,2]=.03
for z in (.2,.7,1.):
    D=np.diag([1,1,z,z,1])
    H=D@base@D; V=D@B1@D; W=D@B2@D
    coeff=z*z*sum(vv*vv/(r-z*z*dd) for vv,dd in zip(v,[.3,.4]))
    q=.4*z*z
    assert z*z*(v@v)<=coeff<=z*z*(v@v)/(1-q)
    trunc=sum(z*z*sum(vv*vv*(z*z*dd)**ell for vv,dd in zip(v,[.3,.4])) for ell in range(6))
    assert 0<=coeff-trunc<=z*z*(v@v)*q**6/(1-q)+1e-16
    eps=1e-4
    top=lambda eta: eigh(H+eta*V+eta*eta*W,eigvals_only=True)[-1]
    actual=(top(eps)+top(-eps)-2*top(0))/(2*eps*eps)
    assert abs(actual/coeff-1)<2e-5
    for u in (6,7):
        trace=lambda eta: np.trace(np.linalg.matrix_power(H+eta*V+eta*eta*W,u))
        act=(trace(eps)+trace(-eps)-2*trace(0))/(2*eps*eps)
        # exact cyclic double-insertion formula; trace(W H^(u-1)) is zero.
        c=(u/2)*sum(np.trace(V@np.linalg.matrix_power(H,l)@V@np.linalg.matrix_power(H,u-2-l)) for l in range(u-1))
        assert abs(c-act)<1e-6
        P=np.diag([1,1,0,0,1]); Q=np.eye(5)-P
        zero_path=u*sum(np.trace(P@V@Q@np.linalg.matrix_power(H,l)@Q@V@P@np.linalg.matrix_power(H,u-2-l)) for l in range(u-1))
        defect_path=(u/2)*sum(np.trace(Q@V@Q@np.linalg.matrix_power(H,l)@Q@V@Q@np.linalg.matrix_power(H,u-2-l)) for l in range(u-1))
        assert abs(c-zero_path-defect_path)<1e-12
print('SV22 distinct single-defect syndromes, isolated top coefficient and resolvent tail: pass')
print('SV22 trace cyclic pair identity, zero-syndrome excursions and both-nonzero remainder: pass')
