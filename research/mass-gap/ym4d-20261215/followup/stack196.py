"""TS196 exact enumeration with floating point on a 12-step positive binary loop."""
from itertools import product
from math import comb, log
import numpy as np

def check():
    h, r, g = 12, 3, 2
    t = np.array([[.81,.19],[.19,.81]])
    states = np.array(list(product([0,1], repeat=h)))
    labels = np.array(list(product([-1.,1.], repeat=2)))
    prob = np.prod(t[states,np.roll(states,-1,axis=1)],axis=1)
    assert abs(prob.sum()-np.trace(np.linalg.matrix_power(t,h)))<1.e-12
    prob /= prob.sum()
    n = len(labels[0])
    def mirror(a):
        ii = (a-np.arange(h))%h
        return states[:,ii] @ (2**np.arange(h-1,-1,-1))
    def channel(v):
        return np.prod((1+v[:,None,:]*labels[None,:,:])/2,axis=2)
    x = 2*states-1
    f = np.diff(x[:,1:4],axis=1)/2
    raw = channel(f)
    prefixes = np.zeros((len(states),len(labels),n))
    for pin in [0,1]:
        idx = states[:,0]==pin
        law = prob[idx]@raw[idx]
        for i in range(n):
            same = np.all(labels[:,None,:i]==labels[None,:,:i],axis=2)
            prefixes[idx,:,i]=(same@(law*labels[:,i]))/(same@law)
    residual = labels[None,:,:]-prefixes
    direct = np.einsum('bi,bij->bj',raw,residual)
    coins = channel(residual.reshape(-1,n)/2).reshape(len(states),4,4)
    private = np.einsum('bi,bij->bj',raw,coins)
    assert np.max(abs(private@labels-direct/2))<1.e-13
    for pin in [0,1]:
        idx = states[:,0]==pin
        assert np.max(abs((prob[idx]@private[idx])/prob[idx].sum()-.25))<1.e-12
        bad = raw[idx]@channel(labels/2)
        assert np.max(abs((prob[idx]@bad)/prob[idx].sum()-.25))>1.e-4
    rev=mirror(2*r+g)
    joint=private.T@(prob[:,None]*private[rev])
    assert np.max(abs(joint.sum(axis=0)-.25))<1.e-12
    match = (labels[:,None,:]==labels[None,:,:]).sum(axis=2)
    pmf = np.array([joint[match==k].sum() for k in range(n+1)])
    base = np.array([comb(n,k)*2.**-n for k in range(n+1)])
    def ret(v,final,gap):
        return prob@(v*v[mirror(2*final+gap)])
    gvals = np.array([ret(direct[:,i],i+2,g+2*(r-i-2)) for i in range(n)])
    assert min(gvals)>0
    assert abs(pmf@np.arange(n+1)/n-.5-gvals.mean()/8)<1.e-12
    assert abs(gvals[0]-ret(direct[:,0],2,g))>1.e-5
    kl = pmf@np.log(pmf/base)
    assert n*gvals.mean()**2/32 <= kl <= (joint*np.log(joint*16)).sum()+1.e-12
    moment=pmf@((np.arange(n+1)-n/2)**2)/n
    pair=private@(labels[:,0]*labels[:,1])
    assert abs(moment-.25-ret(pair,r,g)/(2*n))<1.e-12
    for i in range(n):
        returns=[ret(direct[:,i],i+2,k) for k in range(5)]
        assert all(returns[k]**2 <= returns[k-1]*returns[k+1]+1.e-13 for k in (1,2,3))
    for k in (1,2,3,4):
        c = [ret(x[:,3],3,k+j) for j in range(3)]
        assert abs(4*ret(f[:,1],3,k)-(c[0]-2*c[1]+c[2]))<1.e-12
    # Shared output randomness instead of independent coins would give
    # certain agreement for identical signs with zero conditional mean.
    assert np.mean(labels[:,0]**2)==1 and np.mean(labels[:,0])*np.mean(labels[:,0])==0
    print('TS196 pinned loop, unequal gaps, private signs and count passed')

def global_flip():
    for n in (64,256,512):
        def probs(p):
            return np.array([comb(n,i)*p**i*(1-p)**(n-i) for i in range(n+1)])
        p=(probs(.375)+probs(.625))/2
        assert abs(p@np.arange(n+1)/n-.5)<1.e-12
        assert p@np.log(p/probs(.5))>n*.01
    print('Zero mean agreement excess with extensive count entropy passed')

if __name__=='__main__':
    check()
    global_flip()
