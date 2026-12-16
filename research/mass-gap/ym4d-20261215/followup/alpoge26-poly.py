"""AL26P diagnostics of pointwise proposal, conditional integration, and massless control.

Use python alpoge26-poly.py in the same directory as alpoge26.py.
Finite checks are not rigorous bounds or proof of a mass gap.
"""
import math
import numpy as np
from alpoge26 import cubic_rule


def positive_face(k, beta, re):
    x=beta*(1.+re)
    out=np.ones_like(x)
    term=np.ones_like(x)
    for j in range(1,k+1):
        term=term*x/j
        out=out+term
    return np.exp(-2*beta)*out


def envelope():
    # Actual Wilson plaquette factor for prescribed real parts.
    beta=1.2
    cap=48
    n=math.ceil(max(4*math.e*beta,math.log(2*cap)/math.log(2),2))
    k=n-1
    delta=(2*math.e*beta/n)**n
    assert delta<=1/(2*cap)
    v=np.linspace(-1.,1.,201)
    ratio=positive_face(k,beta,v)/np.exp(-beta*(1.-v))
    assert np.min(ratio)>=1-delta-1e-14 and np.max(ratio)<=1+1e-14
    a=np.exp(-1.)/np.array([np.prod(ratio[:cap]),np.prod(ratio[-cap:])])
    assert np.min(a)>=math.exp(-1)-1e-14 and np.max(a)<=1.
    print(f"pointwise Wilson polynomial envelope: k={k}, per-face analytic deficit {delta:.6g}, final acceptance >=e^-1")


def marginals():
    # Compact q,v with shared plaquette Re(q v^{-1})=<q,v>
    # and individual plaquette staples along prescribed axes. k=2 makes
    # exact separate degree d=4, independent of cubature node coordinates.
    k,beta,d=2,.8,4
    z,t,w=cubic_rule(d)
    q=np.stack([z.real,z.imag,t.real,t.imag],axis=-1).reshape((-1,4))
    w=w.flatten()
    M=(d+1)*(d+2)*(2*d+3)//6
    factor=positive_face(k,beta,q[:,0,None])*positive_face(k,beta,q[:,1][None,:])*positive_face(k,beta,np.clip(q@q.T,-1,1))
    p=factor@w
    Z=w@p
    alpha=p/(M*Z)
    assert np.all(alpha>0) and np.max(alpha)<=1
    assert abs(w@alpha-1./M)<1e-14
    # One marginal at a nongrid actual accepted conditioning candidate.
    u=np.array([1.,2.,3.,4.]);u/=np.linalg.norm(u)
    assert np.min(np.linalg.norm(q-u,axis=1))>1e-3
    pv=positive_face(k,beta,u[0])*positive_face(k,beta,q[:,1])*positive_face(k,beta,q@u)
    norm=w@pv
    zv,tv,wv=cubic_rule(d+2)
    v=np.stack([zv.real,zv.imag,tv.real,tv.imag],axis=-1).reshape((-1,4))
    pv2=positive_face(k,beta,u[0])*positive_face(k,beta,v[:,1])*positive_face(k,beta,v@u)
    norm2=wv.flatten()@pv2
    assert abs(norm-norm2)<1e-14
    alpha2=pv/(M*norm)
    assert np.max(alpha2)<=1 and abs(w@alpha2-1./M)<1e-14
    print(f"two-link polynomial marginal normalizer {Z:.12f}, nongrid conditional quadrature difference={abs(norm-norm2):.3g}; mean conditional accept={1/M:.12f} exactly by algebra")


def scale():
    # All are formal algorithm parameters, not physically executable grids.
    for h in (4,16,10**3,10**6):
        beta,N=4.,64
        n=math.ceil(max(4*math.e*beta,math.log(16*N*h)/math.log(2),2))
        d=6*(n-1)
        m=(d+1)*(d+2)*(2*d+3)//6
        print(f"h={h:>7} degree per face={n-1:>3}, per-link polynomial Haar trials={m}, cell-base proxy beta*N*h={beta*N*h:.0f}")


if __name__=='__main__':
    envelope()
    marginals()
    scale()
    print("AL26P diagnostics: PASS")
