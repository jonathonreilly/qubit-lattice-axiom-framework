"""Finite arithmetic and floating-point checks for (T1)-(T9)."""
from fractions import Fraction as Q
from math import sqrt
import numpy as np

def data(raw,labels,R):
    A=np.asarray(raw,float)
    assert np.linalg.eigvalsh(A).min()>-1e-10
    A=A/np.linalg.norm(A)
    P=A**2
    mu=P.sum(axis=1)
    pair=np.outer(mu,mu)
    labels=np.asarray(labels)
    eq=labels[:,None]==labels
    p=eq@mu
    k=A/np.sqrt(pair)
    u=(k*mu)@k.T
    assert np.allclose(u,(A@A)/np.sqrt(pair))
    assert np.allclose(np.diag(u),1)
    H=1/np.sum((A@A)**2)
    d=1-H*np.trace(A@A@A)**2
    assert abs(d-np.linalg.norm(A-H*np.trace(A@A@A)*(A@A))**2)<1e-10
    D=max(0,d)*H
    assert abs(H*(u*u*pair).sum()-1)<1e-10
    if D<.2:
        assert H*(u*(1-u)*pair).sum() <= 4*sqrt(D)+1e-10
    E=((k-sqrt(R)*eq)**2*pair).sum()
    b=mu@((1-np.sqrt(R*p))**2)
    mismatch=P[~eq].sum()
    assert max(b,mismatch)<=E+1e-10
    G=(eq@P)*(mu/p)[:,None]
    support=P>0
    e=P[support]@np.log(P[support]/G[support])
    assert E<=3*(e+2*mismatch+b)+1e-10
    ell=((np.sqrt(P)-np.sqrt(G))**2).sum()
    assert E<=3*(ell+2*mismatch+b)+1e-10
    assert ell+2*mismatch+b<=19*E+1e-10
    assert ell<=e+1e-10
    prob=P/mu[:,None]
    Qlaw=eq*pair/p[:,None]
    J=2*(Qlaw*(1-u)).sum()
    assert ell-1e-10<=J<=2*ell+1e-10
    def reveal(first,second):
        # Reveal parity first, then which element of that parity.
        total=0.
        for bit in (0,1):
            x,y=first[bit::2],second[bit::2]
            s,t=x.sum(),y.sum()
            total+=(sqrt(s)-sqrt(t))**2
            if s*t>0:
                total+=sqrt(s*t)*np.sum((np.sqrt(x/s)-np.sqrt(y/t))**2)
        return total
    assert abs(ell-sum(v*reveal(x,y/v) for v,x,y in zip(mu,prob,G)))<1e-10
    assert abs(J-sum(Qlaw[i,j]*reveal(x,y) for i,x in enumerate(prob)
                     for j,y in enumerate(prob)))<1e-10
    if p.max()<=3/R and len(set(labels))<=2*R+1 and E<=.5:
        assert H<=12*R and D<=2000*R*E*(1+R*E)+1e-10
    # First random pivot hitting the union. Check both the separation
    # estimate and the mass bound with nonuniform pivot probabilities.
    within=u>=7/8
    w=(u*(1-u))@mu
    good=(H*(u**2@mu)>=.5)&(H*(u**2@mu)<=2)&(H*w<=1/64)
    for i in np.where(good)[0]:
        assert 0.38/H<=mu@within[i]<=3/H+1e-10
        for j in np.where(u[i]>1-1/128)[0]:
            sep=(mu@(within[i]^within[j]))/(mu@(within[i]|within[j]))
            assert sep<=64*H*w[i]+1e-10
    return D,E,e,mismatch

for size in (2,3,5):
    labels=np.repeat(np.arange(size),2)
    signal=(labels[:,None]==labels).astype(float)
    assert data(signal,labels,size)[1]<1e-20
    for noise in (1e-5,.001,.12,1):
        raw=signal+noise*(1+np.eye(len(labels)))
        data(raw,labels,size)
        data(raw,np.arange(len(labels))%2,2)
        data(raw,np.zeros(len(labels)),1)
D,E,e,a=data(np.diag([2,1]),[0,1],2)
assert D>.01 and E>.01 and abs(e)<1e-10 and a==0
D,E,e,a=data([[2,1],[1,2]],[0,0],1)
assert a==0 and E>.01 and e>.01
# An actual near pair can be separated by a third pivot. In the row
# geometry at angles 0, .08 and .55, a difference lies in the middle shell.
from math import cos
assert cos(.08)>1-1/128 and cos(.55)<7/8<cos(.55-.08)
assert Q(1,2)-7*Q(1,64)>Q(3,8)
for n in range(50,101):
    t=Q(n,100)
    assert t*t+3*t*(1-t)>=1
print("Row geometry, label balance, prefix, resampling, affinity and entropy controls passed.")
