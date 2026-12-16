#!/usr/bin/env python3
"""Finite diagnostics for TL25 (not independent or formal verification)."""
import math
import numpy as np
rng=np.random.default_rng(25)
def norm(p): return p/p.sum()
def osc(v): return v.max()-v.min()
def tv(p,q): return abs(p-q).sum()/2
def coeff(K): return max(tv(p,q) for p in K for q in K)
# Discretized S3 with arbitrary positive unary weights
V=rng.normal(size=(9,4)); V/=np.linalg.norm(V,axis=1)[:,None]
for beta in [.1, .7, 2., 4.]:
    d=math.tanh(beta); H=np.exp(beta*V@V.T)
    a=np.exp(rng.normal(size=9)*3); b=np.exp(rng.normal(size=9)*3)
    J=H*a[:,None]*b[None,:]; J/=J.sum()
    mu=J.sum(1); nu=J.sum(0); K=J/mu[:,None]; Kr=J.T/nu[:,None]
    s=np.linalg.svd(J/np.sqrt(mu[:,None]*nu[None,:]),compute_uv=False)
    assert coeff(K)<=d+1e-12 and coeff(Kr)<=d+1e-12 and s[1]<=d+1e-12
    assert abs(s[0]-1)<1e-12
    # log ratio oscillation and normalized central mixture bound
    x=np.exp(rng.normal(size=9)*5); y=np.exp(rng.normal(size=9)*5)
    assert osc(np.log((H@x)/(H@y)))<=d*osc(np.log(x/y))+1e-12
    L=5
    fields=[np.exp(rng.normal(size=9)) for _ in range(L-1)]
    def msg(i):
        m=H[:,i]
        for g in fields: m=H@(g*m); m/=m.sum()
        return m
    p=np.array([norm(a*msg(i)*msg(j)) for i in range(9) for j in range(9)])
    eps=8*beta*d**(L-1)
    assert np.max(abs(np.log(p[:,None,:]/p[None,:,:])))<=eps+1e-12
    # correlated mixtures of two independent lines (one conditioning gives product)
    n=p.shape[0]; chosen=rng.choice(n,size=4)
    prod=np.array([np.outer(p[i],p[j]).ravel() for i,j in zip(chosen,chosen[::-1])])
    q=norm(rng.random(4))@prod; r=norm(rng.random(4))@prod
    assert np.max(abs(np.log(q/r)))<=2*eps+1e-12
    # two conditional line pair operators independent, centered norm max, not sum
    ss=np.linalg.svd(np.kron(J/np.sqrt(mu[:,None]*nu[None,:]),J/np.sqrt(mu[:,None]*nu[None,:])),compute_uv=False)
    assert abs(ss[1]-s[1])<1e-12
    # one-dimensional nonhomogeneous normalized chain, actual centered covariance
    w=np.exp(rng.normal(size=9))
    J2=J@((H*w[None,:])/(H@w)[:,None])
    mu2=J2.sum(1); nu2=J2.sum(0)
    s2=np.linalg.svd(J2/np.sqrt(mu2[:,None]*nu2[None,:]),compute_uv=False)
    assert s2[1]<=d*d+1e-12
    f=rng.normal(size=9); g=rng.normal(size=9)
    v1=mu2@f**2-(mu2@f)**2; v2=nu2@g**2-(nu2@g)**2
    assert np.sum(J2*(f[:,None]-g[None,:])**2)>=(1-d*d)*(v1+v2)-1e-12
    print(f'beta={beta:.1f} TV={coeff(K):.8f} singular={s[1]:.8f} bound={d:.8f} two-step={s2[1]:.8f}')
# Two highly correlated bits, common sigma-field trivial but separate erasures cheap.
for e in [.1,.01,.001]:
    prob=np.array([[1-e,e],[e,1-e]])/2
    f=np.array([-1.,1.]); var_cond=1-(1-2*e)**2
    assert abs(sum(prob.sum(0)*(1-(prob.T@f/prob.sum(0))**2))-var_cond)<1e-12
    print(f'correlated labels epsilon={e} one-color-erasure={var_cond:.8g}, global variance=1')
# Gaussian control: n^3 sites, dense independent subset k=N/2; regulator m=n^-2.
for n in [8,32,128,512]:
    m=n**-2; E=2*math.asinh(m/2); Q=m*math.sqrt(4+m*m)
    print(f'massless n={n} physical_edge={n*E:.8g} conditional_var_bound={0.5*Q/(6+m*m):.8g}')
print('TL25 diagnostics passed')
