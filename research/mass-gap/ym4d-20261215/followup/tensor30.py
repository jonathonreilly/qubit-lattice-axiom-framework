"""TD30 diagnostics. Finite matrix and abelian analogues only."""
import numpy as np
from itertools import product
from math import exp, pi, log, sqrt

def power(T, z):
    u, Q = np.linalg.eigh(T)
    return (Q * np.exp(z*np.log(u))) @ Q.T

def sn(A, p):
    return np.linalg.norm(np.linalg.svd(A, compute_uv=False), ord=p)

def test_schatten():
    T = np.array([[1,.52,.001],[.52,1,.46],[.001,.46,.99]])
    T /= np.linalg.eigvalsh(T)[-1]
    m = power(T,.5).min()
    assert m < -.01
    rng = np.random.default_rng(312)
    worst, cnt = 0,0
    for p,n,w in [(2,7,2),(4,13,3),(8,29,3),(16,37,2),(32,97,3)]:
        rem=n-p*w
        d=rem/p
        for _ in range(48):
            A=np.linalg.matrix_power(T,w)*rng.uniform(size=T.shape)*np.exp(2j*pi*rng.random(T.shape))
            t=rng.random()*d
            lhs=sn(power(T,t)@A@power(T,d-t),p)**p
            B=A
            j=p
            while j>2:
                B=max([B.conj().T@B,B@B.conj().T],
                      key=lambda M: sn(power(T,d)@M@power(T,d),j//2))
                j//=2
                d*=2
            rhs=max(np.trace(C@np.linalg.matrix_power(T,rem)).real
                    for C in [B.conj().T@B,B@B.conj().T])
            assert lhs <= rhs + 1e-12
            assert rhs <= np.trace(np.linalg.matrix_power(T,n)) + 1e-12
            assert lhs <= rhs*(1+1e-7)
            worst=max(worst,lhs/rhs); cnt+=1
            d=rem/p
        assert abs(sn(power(T,n/p),p)**p - np.trace(power(T,n)))<1e-11
    print(f'fractional min={m:.5f}, dyadic cases={cnt}, max ratio={worst:.6f}')
    # Three disjoint active slabs, unequal budgets. Complex shifts preserve total.
    n=37; Z=np.trace(power(T,n))
    widths=[2,3,2]; p=[8,8,16]; remain=n-sum(n/q for q in p)
    mx=0
    for _ in range(128):
        z=rng.uniform(-1,1,size=3)+1j*rng.normal(size=3)
        H=np.eye(3,dtype=complex)
        for i,(w,q) in enumerate(zip(widths,p)):
            a=(n/q-w)/2
            A=power(T,w)*np.exp(2j*pi*rng.random(T.shape))
            g=remain/3+z[(i+1)%3]-z[i]
            H=H@power(T,a)@A@power(T,a+g)
        mx=max(mx,abs(np.trace(H))/Z)
    assert mx<=1+1e-12
    print(f'complex mixed-budget max={mx:.6f}')

def marks():
    # Even-parity product of circular Z2 increments. Marked weights
    # normalize separately, including exact deletion. No Wilson inference.
    beta=4.
    bits=np.array(list(product([0.,1.],repeat=9)))
    h=2*bits[(bits.sum(axis=1)%2)==0]
    law=np.exp(-beta*h.sum(axis=1)); law/=law.sum()
    k=lambda t:(1+exp(-2*t))/2
    F=np.exp(beta*h)*k(beta)/k(0)
    prod=law@F.prod(axis=1)
    second=law@(F[:,0]**2)
    assert prod<=1 and second>1
    print(f'disjoint deletions={prod:.6f}, coincident second={second:.6f}')

def massless():
    # Subcube of independent oscillator occupations at t=log L.
    for L in (512,2048,8192):
        t=log(L); J=int(L/(12*t)); q=(2*J+1)**3-1
        max_omega=2*pi*sqrt(3)*J/L
        assert t*max_omega<1
        print(f'L={L}, occupied modes={q}, lower log M={q*log(1+exp(-1)):.2f}')

if __name__=='__main__':
    test_schatten(); marks(); massless()

def folded_grid():
    from math import factorial
    cases=0
    for K in (2,4,8,16,32,64):
        for r in (2,4,8,16,32,64):
            if r>K: continue
            H=40; B=H*K//r
            cells=[tuple(range(H//2,B,H))]
            while len(cells)<r:
                cut=len(cells)*B
                cells+= [tuple(2*cut-x for x in cell) for cell in cells]
            assert sorted(sum(cells,()))==list(range(H//2,H*K,H))
            assert sorted({cell[0]//B for cell in cells})==list(range(r))
            assert all(len({x//B for x in cell})==1 for cell in cells)
            assert factorial(r)/r**r >= exp(-r)
            cases+=1
    print(f'folded-grid cases={cases}')

if __name__=='__main__':
    folded_grid()
