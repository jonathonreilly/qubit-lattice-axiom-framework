"""TW34. Finite checks using NumPy. No simulation of the Wilson field."""
from fractions import Fraction as F
from itertools import combinations, permutations
import numpy as np


def powers():
    assert max(-3+4*F(1,2),-2+F(3,2)*F(1,2),-F(3,2)) == -1
    assert -2*F(1,2) == -1
    assert 3*F(5,8)*2-5 < 0 and 3*F(4,5)*2-5 < 0
    assert 4*F(3,4)-4 == -1 and 3*F(21,40) < F(21,5)
    assert F(21,40)*4 == F(21,10)
    assert F(21,10)*2 == F(21,5)
    for m in (16,64,256,1024,4096):
        levels=[1 << j for j in range(m.bit_length())]
        total=sum(s**4*(m**-3 + m**-2*s**(-2.5)+m**(-1.5)*s**-4)
                  if s*s<=m else s**(-2) for s in levels)
        assert total*m < 5
    print('shell and volume powers checked')


def pole():
    # A positive exponential lag kernel carrying almost no finite-window mass.
    for T in (4,16,64,256,1024):
        w = F(1,T*T)
        loss = F(1,T**4)
        assert w*T == F(1,T) and w/loss == T*T
        r = 1-float(loss)
        a = np.array([float(w)*r**l for l in range(2*T)])
        fejer = a @ (1-np.arange(len(a))/(2*T))
        assert a[:T].sum() <= 2*fejer and a[:T].sum() <= 1/T
    print('a capped vanishing pole can have inverse moment T^2')


def gram():
    # g(l)=(l+1)^-5 is a positive mix of exponential kernels, gapless.
    t=np.arange(1,65,dtype=float)
    covariance = (1+abs(t[:,None]-t[None,:]))**-5 + 1.5*np.eye(len(t))
    hankel = (t[:,None]+t[None,:])**-5
    assert np.linalg.eigvalsh(covariance)[0] >= 1.5 and hankel[-1,-1]<1.e-10
    rng=np.random.default_rng(801)
    e=rng.normal(size=192)/1000
    for s in (0,1,64):
        H=e[(s+t[:,None]+t[None,:]-1).astype(int)]
        assert np.linalg.norm(H,2)<=np.abs(e).sum()
    print('white path floor coexists with final cut weight %.4g'%hankel[-1,-1])


def tensor():
    rng=np.random.default_rng(34)
    F=rng.normal(size=(7,7))
    M=F.T @ F/7 + np.eye(7)
    labels=[p for p in combinations(range(7),2) if p[1]-p[0]>=2]
    Q=np.zeros((49,len(labels)))
    for k,p in enumerate(labels):
        for x,y in permutations(p):
            Q[7*x+y,k]=2**-.5
    ref=Q.T@np.kron(M,M)@Q
    per=np.array([[sum(np.prod([M[i,j] for i,j in zip(p,q)]) for q in permutations(a))
                   for a in labels] for p in labels])
    assert np.max(abs(per-ref)) < 1.e-13 and np.linalg.eigvalsh(ref)[0]>=1
    delta=.004
    for b in (1,3,50):
        v=np.linalg.eigvalsh(M)
        shifted=v+delta
        assert max(shifted/v)**b<=(1+delta)**b
    print('separated symmetric compression, permanent and independent-power checks passed')


def ages():
    t=16.*8.**np.arange(7)
    T=t[-1]
    def H(s):
        # Weighted prediction with unit limiting diagonal.
        return (2*np.sqrt(t[:,None]*t[None,:])/(s+t[:,None]+t[None,:]))**5
    H0=H(0)
    lo,hi=np.linalg.eigvalsh(H0)[[0,-1]]
    assert lo>.70 and hi<1.30
    upper=np.linalg.norm(H(-2*np.floor(t[0]/2)),2)/lo
    low=np.linalg.norm(H(2*8*T),2)/lo
    assert upper*np.exp(-10)<.25 and low*np.exp(2*8*.05)<.25
    adjacent=np.arange(1000.,1007.)
    raw=(2*np.sqrt(adjacent[:,None]*adjacent[None,:])/(adjacent[:,None]+adjacent[None,:]))**5
    assert np.linalg.eigvalsh(raw)[0]<1.e-10
    print('geometric ages spectrum [%.5g,%.5g], shifted ratios %.5g and %.5g'%(lo,hi,upper,low))
    print('dense neighboring ages fail the uniform floor in this control')


if __name__=='__main__':
    powers()
    pole()
    gram()
    tensor()
    ages()


def exact_determinants():
    def det(t):
        a = [[F(1,x+y) for y in t] for x in t]
        result = 1
        for j,x in enumerate(t):
            pivot = a[j][j]
            result *= 2*x*pivot
            for k in range(j+1,len(t)):
                factor = a[k][j]/pivot
                for b in range(j,len(t)):
                    a[k][b] -= factor*a[j][b]
        return result
    t=(1,2,7,17,29,55)
    value=F(1)
    for x,y in combinations(t,2):
        value *= F(x-y,x+y)**2
    assert value == det(t)
    for x in t:
        diag=F(1)
        for y in t:
            if y!=x:
                diag *= F(x+y,x-y)**2
        assert diag==det(tuple(y for y in t if y!=x))/value
    for r in (F(1,7),F(3,4),F(100,101)):
        g=r/(1-r*r)
        a=(r+1/r)*(1+r*r)/4-r
        assert 2*a*a*g*g==(1-r*r)**2/8
    print('exact Cauchy determinant, all six cofactor ratios and oscillator weight passed')


if __name__=='__main__':
    exact_determinants()


def momentum_sectors():
    # One cyclic coordinate, equality as the forbidden spatial event.
    from itertools import combinations_with_replacement
    n=29
    labels=list(range(-3,4))
    p=np.arange(n)
    f={k:np.exp(2j*np.pi*k*p/n)/np.sqrt(n) for k in labels}
    for k in range(-6,7):
        cols=[]
        for i,j in combinations_with_replacement(labels,2):
            if i+j==k:
                cols.append(f[i]*f[j]*(1 if i==j else np.sqrt(2)))
        diag=np.column_stack(cols)
        H=diag.conj().T@diag
        eig=np.linalg.eigvalsh(H)
        assert eig[0]>-1.e-12 and eig[-1]<=1+1.e-12
        assert np.trace(H).real<=2*len(cols)/n+1.e-12
        assert (eig>1/8).sum()<=16*len(cols)/n
    print('two-leg collision trace and compression checked in 13 momentum sectors')


if __name__=='__main__':
    momentum_sectors()
