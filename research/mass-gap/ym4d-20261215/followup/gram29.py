"""Finite checks for GR29 and the KT28D time cancellation. Python 3, NumPy."""
from itertools import product, combinations
from math import comb, exp, expm1, factorial, prod, sqrt
import numpy as np


def latitude(n):
    th=np.pi*np.arange(1,n+1)/(n+1)
    return np.cos(th),2*np.sin(th)**2/(n+1)


def matrix_test():
    x,w=latitude(640)
    y=1-x*x
    deleted_sum=False
    dropped_shift=False
    for j,r in product(range(4),[0.,.25,3.,16.,64.,128.]):
        h=np.arange(7-j)
        k=h+j
        wt=w*y**j*np.exp(r*(x-1))
        wt/=wt.sum()
        raw=np.column_stack([(1-x)**int(i) for i in h])
        dr=np.column_stack([np.zeros_like(x)]+[-i*(1-x)**(i-1) for i in h[1:]])
        Q,U=np.linalg.qr(np.sqrt(wt[:,None])*raw)
        # Direct spatial gradient. Angular eigenvalue j(j+1) is on S^2.
        delta=(dr-j*(x/y)[:,None]*raw)*np.sqrt((wt*y)[:,None])
        deriv=np.linalg.solve(U.T,delta.T).T
        H=deriv.T@deriv + Q.T@((j*(j+1)/y)[:,None]*Q)
        X=Q.T@(x[:,None]*Q)
        base=np.diag(k*(k+2))
        shift=np.diag(np.cumsum(X.diagonal())-X.diagonal())
        windows=np.zeros_like(X)
        for ell in range(1,1+int(k.max())):
            mask=k>=ell
            windows[np.ix_(mask,mask)]+=X[np.ix_(mask,mask)]
        assert np.max(np.abs(H-base-r*(shift+windows))) < 1.e-6
        target=np.diag(k*(k+2)+r*(k+h))
        assert np.linalg.eigvalsh(target-H).min()>-1.e-6
        deleted_sum |= np.linalg.eigvalsh(base-H).min() < -1
        dropped_shift |= np.linalg.eigvalsh(np.diag(k*(k+2)+r*k)-H).min() < -1
    assert deleted_sum and dropped_shift
    print("Weighted gradient quadrature, degree majorant and two omitted-term controls passed.")


def projections():
    # True product of tilted S^3 latitude laws. Test all polynomials in the
    # indicated rectangular link degrees with at most q touched coordinates.
    x,w=latitude(48)
    b,q,s,beta=2,2,3,1.
    ix=[t for t in product(range(b+1),repeat=s) if sum(k>0 for k in t)<=q]
    exps=np.array(ix).T
    n=len(ix)
    G,H,H0=[],[],[]
    for r,t in zip((1.,2.,6.),exps):
        W=w*np.exp(r*(x-1))
        W/=W.sum()
        X=x[:,None]**t
        dx=t*x[:,None]**np.maximum(t-1,0)
        G.append(X.T@(W[:,None]*X))
        H.append(dx.T@((W*(1-x*x))[:,None]*dx))
        H0.append(w@X)
    gram=prod(G)
    grad=sum(H[i]*prod(G[j] for j in range(s) if j!=i) for i in range(s))
    haar=prod(H0)
    P=np.zeros((n,n))
    P[0]=haar
    J=np.eye(n)-P
    rank1=P.T@gram@P
    assert np.linalg.eigvalsh(gram-rank1).min() < -.01 # no Haar contraction
    B=b*(b+2+12*beta)
    M=q*B # all selected links conditionally independent in this product test
    C=(prod(1+sqrt(3)*B/(j*(j+2)) for j in range(1,b+1))-1)/sqrt(B)
    L=sum(sqrt(comb(s,k)/factorial(k))*(C*sqrt(M))**k for k in range(1,q+1))
    assert np.linalg.eigvalsh(M*gram-grad).min()>-1.e-10
    assert np.linalg.eigvalsh(grad-(M/L**2)*(J.T@gram@J)).min()>-1.e-10
    assert np.linalg.eigvalsh(grad-M*(J.T@gram@J)).min()<-.1
    # Direct check of the expansion with noncommensurate degrees per term.
    projected=np.zeros_like(P)
    for k in range(q+1):
        for A in combinations(range(s),k):
            component=np.eye(n)
            for e in A:
                Pe=np.zeros_like(P)
                for col,t in enumerate(ix):
                    z=list(t)
                    z[e]=0
                    Pe[ix.index(tuple(z)),col]=H0[e][col]
                component=component@(Pe-np.eye(n))
            projected+=component
    assert np.allclose(projected,P)
    print("Tilted product projection and mixed-order expansion passed. Haar contraction rejected.")


def covering():
    for n in range(4,24):
        hits=np.zeros((3,n,n),int)
        for axis,shift in product(range(3),range(n)):
            chosen={(i+shift)%n for i in range(0,n-1,2)}
            mask=(np.add.outer(np.arange(n),np.arange(n))%n)
            active=np.isin(mask,list(chosen))
            for direction in (0,1):
                assert not np.any(active & np.roll(active,1,axis=direction))
            hits[axis]+=active
        assert np.all(hits==n//2)
    print("Fractional cover n=4 through 23 passed, including periodic seams.")


def temporal():
    # Two-state reversible chain with centered coordinate of variance one.
    # A block weight vector v has innovation coefficients via backward recursion.
    for m,rate in product((1000,1717),(1.,.11,1.e-6,1.e-9)):
        mu=rate/m
        u=exp(-mu)
        den=sqrt(m*(-expm1(-mu)))
        t=np.arange(1,2*m+1)
        v=np.where(t<=m,-exp(-rate),1.)/(m*den)
        # Scalar predictor errors and Gram matrices for four disjoint blocks.
        z=np.zeros(len(t)+1)
        for k in reversed(range(2*m)):
            z[k]=v[k]+u*z[k+1]
        past=u*z[0]
        tail=(-expm1(-2*mu))*np.dot(z[m:],z[m:])
        norm=past**2+(-expm1(-2*mu))*np.dot(z,z)
        assert abs(past)<1.e-7
        assert exp(-2)/3<=tail<=norm<=2.000001
        end=np.dot(v,np.exp(-mu*(2*m-t)))
        first=np.dot(v,np.exp(-mu*t))
        gram=np.eye(4)*norm
        for i,j in combinations(range(4),2):
            lag=(j-i)*(2*m+2)-2*m
            gram[i,j]=gram[j,i]=end*exp(-mu*lag)*first
        assert np.max(np.abs(gram-np.eye(4)*norm)) < 1.e-7
        assert np.tanh(mu)/den**2 <= 2/m
        if rate==1.:
            wrong=np.where(t<=m,-1.,1.)/(m*den)
            assert abs(np.dot(wrong,np.exp(-mu*t)))>.1
        if rate<1.e-8:
            assert np.exp(-mu*(4*m+2))>.99999
    print("Temporal innovation bounds passed. Missing prediction factor and ordinary windows detected.")


if __name__=="__main__":
    matrix_test()
    projections()
    covering()
    temporal()
