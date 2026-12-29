"""MX268. Finite comparison of common and refreshed choices."""
from itertools import product
from math import prod, sqrt, exp, log, pi
import numpy as np


def trajectory(x, branch):
    p = q = u = 1.
    score = refresh = 0.
    for i,b in enumerate(x):
        a = .08 + ((sum(x[:i])+2*i) % 5)*.11
        c = .92 - ((sum(x[:i])+3*i) % 4)*.13
        if branch:
            a,c = .01,.99
        cost = 1-sqrt(a*c)-sqrt((1-a)*(1-c))
        score += u*cost
        refresh += cost
        p *= a if b else 1-a
        q *= c if b else 1-c
        u = 2*sqrt(p*q)/(p+q)
    return p,q,score,refresh


for branch in [False,True]:
    vals = [trajectory(x,branch) for x in product([0,1], repeat=9)]
    mu = 1-sum(sqrt(p*q) for p,q,_,_ in vals)
    def mean(f):
        return sum((p+q)*f(r,s)/2 for p,q,r,s in vals)
    assert abs(mean(lambda r,s:r)-mu)<1e-11
    assert mean(lambda r,s:r*r)<=2*mu
    assert mean(lambda r,s:s)>mu+.01
    for t in [.03,.1,log(2),1.,1.5,3.,5.]:
        assert mean(lambda r,s:max(r-t,0))<=mu*exp(-t)+1e-12
        assert mean(lambda r,s:min(r,t))>=mu*(1-exp(-t))-1e-12
    if branch:
        assert max(r for _,_,r,_ in vals)>1

# A positive, nonsymmetric selected kernel. The upper alone would miss
# the contribution of the two marginals to the lower.
for f in [.01,.25,.9,1.]:
    a = np.diag([1.,f,.5]) @ np.array([[8.,2.,1.],[2.,7.,1.],[1.,1.,5.]])
    a /= np.linalg.norm(a)
    sig = np.linalg.norm(a,2)
    aff = np.linalg.norm(a,axis=1) @ a @ np.linalg.norm(a,axis=0)
    assert sig**3 < aff < sig
assert (1-exp(-pi))**(-6)>10/9
print("MX268 common mixture, stopping and singular-value controls passed")
