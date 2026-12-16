"""Finite diagnostics for CH21; truncated matrices only, not continuum proof."""
import numpy as np
from scipy.special import ive
from scipy.linalg import expm, eigvalsh
from math import exp, log

# One-link finite-degree multipliers, including even labels.
ls=np.arange(7)
E=ls*(ls+2)/2
errors=[]
for beta in (100,500,2500):
    cs=ive(ls+1,beta)/ive(1,beta)
    errors.append(np.max(np.abs(-beta*np.log(cs)-E)))
    assert np.all(cs <= np.exp(-ls/beta)+1e-12)
assert errors[0] > errors[1] > errors[2]
assert errors[2]<.01
print("One-link Casimir scaling at fixed sample degrees and exponential domination: pass")

# Finite noncommuting truncation; use different labels and actual symmetric
# splitting, and compare raw traces and varying top, not only strong powers.
K=np.diag(E)
V=np.zeros((len(E),len(E)))
for j in range(len(E)-1):
    V[j,j+1]=V[j+1,j]=.1
V[2,2]=.07
H=K-V
t=1.3
target=expm(-t*H)
eigs=eigvalsh(target)
r0=eigs[-1]
M0=np.trace(target)/r0
errs=[]; traces=[]; heats=[]
for beta in (50,100,200,500,1000):
    cs=ive(ls+1,beta)/ive(1,beta)
    C=np.diag(cs)
    A=expm(V/(2*beta))
    T=A@C@A
    u=round(t*beta)
    X=np.linalg.matrix_power(T,u)
    vals=eigvalsh(X)
    errs.append(np.linalg.norm(X-target,ord=2))
    traces.append(abs(np.trace(X)-np.trace(target)))
    heats.append(abs(np.trace(X)/vals[-1]-M0))
    upper=np.sort(np.exp(u/beta*np.linalg.norm(V,ord=2))*np.exp(-u/beta*ls))
    assert np.all(vals<=upper+1e-11)
assert all(a>b for a,b in zip(errs,errs[1:]))
assert all(a>b for a,b in zip(traces,traces[1:]))
assert all(a>b for a,b in zip(heats,heats[1:]))
assert max(errs[-1],traces[-1],heats[-1])<.0003
# Fixed top 1 is incorrect; V shifts E0.
assert abs(r0-1)>.001 and abs(np.trace(target)-M0)>.001
print("Noncommuting norm limit, true top and trace convergence, min-max tail samples: pass")

# Independent volume/time normalization does not create a weak physical coupling.
kappa=.03
for beta in (10,100,1000):
    gamma=kappa/beta
    assert abs(beta*2*gamma-2*kappa)<1e-12
    zeta=kappa/np.sqrt(beta)
    assert abs(beta*zeta*zeta-kappa*kappa)<1e-12
    a_s=.1; a_t=a_s/beta
    # β_t a_t/a_s and β_s a_s/a_t are bare quadratic coefficients;
    # a time rescaling does not change their product.
    assert abs((beta*a_t/a_s)*(2*gamma*a_s/a_t)-2*kappa)<1e-12
for n in (100,1000):
    gap=4*np.pi/n
    assert gap<.13 and 1/(1-exp(-gap))>1.25
print("Bare anisotropy product and massless spatial-volume failure controls: pass")
