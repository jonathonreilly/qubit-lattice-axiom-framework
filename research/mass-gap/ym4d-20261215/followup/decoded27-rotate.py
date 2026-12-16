"""KT27R finite covering and seam tests."""
import itertools as it
import numpy as np
axes=range(4); F=list(it.combinations(axes,2)); D=list(it.combinations(axes,3))
Sf=[set(p for p in F if i in p) for i in axes]
Dc=[set(p for p in D if i in p) for i in axes]
assert all(sum(p in s for s in Sf)==2 for p in F)
assert all(sum(p in s for s in Dc)==3 for p in D)
rng=np.random.default_rng(277)
prob=rng.random(100);prob/=prob.sum()
h=rng.uniform(0,2,(100,len(F))); ok=rng.random((100,len(D)))>.3
beta=3.;theta=.2
lhs=prob@(ok.prod(axis=1)*np.exp(theta*beta*h.sum(axis=1)))
rhs=1.
for i in axes:
    fi=[F.index(p) for p in Sf[i]]; di=[D.index(p) for p in Dc[i]]
    g=ok[:,di].prod(axis=1)*np.exp(theta*beta*h[:,fi].sum(axis=1)/2)
    rhs*=(prob@g**4)**.25
assert lhs<=rhs+1e-12
print("fractional common-law Holder, faces counted twice and cubes thrice: PASS")
n=5; X=rng.uniform(.1,1,(n,n)); B0=X@X.T+np.eye(n)
B=np.block([[B0,.15*B0],[.15*B0,B0]]); U=np.roll(np.eye(2*n),n,axis=0)
ev,V=np.linalg.eigh(B); root=(V*np.sqrt(ev)[None,:])@V.T
steps=[]; costs=[1.,2.1,1.3,1.7]
for a in costs:
    X=rng.normal(size=(n,n)); C=X@X.T; C/=np.linalg.eigvalsh(C)[-1]
    C=np.block([[C,np.zeros_like(C)],[np.zeros_like(C),C]])
    S=a*root@C@root
    assert np.linalg.eigvalsh(a*B-S).min()>-1e-10
    steps.append(S)
x=U.copy()
for S in steps:x=S@x
assert abs(np.trace(x))<=np.prod(costs)*np.trace(np.linalg.matrix_power(B,4))*(1+1e-12)
assert abs(np.trace(np.linalg.matrix_power(B,4)@U))<=np.trace(np.linalg.matrix_power(B,4))*(1+1e-12)
assert np.linalg.norm(steps[0]@steps[1]-steps[1]@steps[0])>1e-6
print("noncommuting marked positive factors, common-period norm-one seam: PASS")
