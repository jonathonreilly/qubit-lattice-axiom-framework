"""SC280 checks. Python 3, NumPy. Finite algebra controls, no Wilson simulation."""
import numpy as np
from fractions import Fraction as Q
from itertools import product
from math import exp

def trpow(A,n):
    return np.trace(np.linalg.matrix_power(A,n))

def test_polar():
    # Three binary chords, with crossing commuting with every flip.
    N, beta = 8, 1.1
    U=[np.eye(N)[[i^z for i in range(N)]] for z in range(N)]
    C=np.array([[0.4**((i^j).bit_count()) for j in range(N)] for i in range(N)])
    forms=[1,2,3,5,6]
    def spatial(keep):
        vals=[[(-1)**((u&i).bit_count()) for u in keep] for i in range(N)]
        return np.diag(np.exp(-beta*(len(keep)-np.array(vals).sum(axis=1))/2))
    D=spatial(forms)
    T=D@C@D
    l,F=np.linalg.eigh(T)
    rho=l[-1]
    R=T/rho
    root=(F*np.sqrt(l/rho))@F.T
    assert np.linalg.norm(T@U[1]-U[1]@T)>0.1
    for z in range(N):
        kept=[i for i in forms if (z&i).bit_count()%2==0]
        b=len(forms)-len(kept)
        M=spatial(kept)
        np.testing.assert_allclose(D@U[z]@D,exp(-beta*b)*M@M@U[z],atol=1e-12)
        A=root@U[z]@root
        E=M@C@M/rho
        sing=np.linalg.svd(A,compute_uv=False)
        np.testing.assert_allclose(sing,exp(-beta*b)*np.linalg.eigvalsh(E)[::-1],atol=1e-12)
        for j in (4,5,6):
            np.testing.assert_allclose(sum(sing**j),exp(-beta*b*j)*trpow(E,j),rtol=2e-10)
            if j%2==0:
                np.testing.assert_allclose(trpow(R@U[z],j),sum(sing**j),rtol=2e-10)
    group=[0,3,4,7]
    for a in range(N):
        P=sum((-1)**((a&i).bit_count())*U[i] for i in group)/len(group)
        np.testing.assert_allclose(P@P,P)
        np.testing.assert_allclose(np.linalg.eigvalsh(P@R@P),
                                   np.linalg.eigvalsh(root@P@root),atol=1e-12)
        assert np.linalg.norm(root@P@root-P@R@P)>1e-4

def test_counts():
    for k in range(2,6):
        for rows in product(range(1<<k),repeat=2):
            M=[a for a in range(1<<k) if all((a&r).bit_count()%2==0 for r in rows)]
            dual={0,*rows,rows[0]^rows[1]}
            x=Q(1,7)
            y=sum(x**a.bit_count() for a in M)
            assert y*len(dual)==sum((1+x)**(k-a.bit_count())*(1-x)**a.bit_count() for a in dual)
            assert y>=(1+x)**k/4
    assert 2**16 < 32**7
    # An independent hidden level survives if carried through the observation.
    m=64
    slow=Q(m*m-1,m*m)
    fast=Q(m-1,m)
    assert 1+slow**(8*m)>Q(10,9)>1+fast**(8*m)
    # If the hidden bit itself is erased, the normalized compressed heat is one.
    P=np.ones((2,2))/2
    R=P+float(slow)*(np.eye(2)-P)
    assert trpow(R,8*m)>10/9>trpow(P@R@P,8*m)


def test_enlargement():
    # Chosen sign changes need not have disjoint face supports.
    image=[0,0b1111,0b111100,0b1111^0b111100]
    H=[0, (1<<13)-1, ((1<<13)-1)<<13, (1<<26)-1]
    t=Q(1,20)
    k=2
    S=sum(t**a.bit_count() for a in H if a)
    lhs=sum(t**(z^a).bit_count() for z in H if z for a in image)
    assert lhs<=2**k*t**(-4*k)*S
    assert all((a^z).bit_count()>=z.bit_count()-4*k for z in H for a in image)

if __name__=="__main__":
    test_enlargement()
    test_polar()
    test_counts()
    print("SC280 erasure, singular list, code lower bound and hidden-level controls passed")

