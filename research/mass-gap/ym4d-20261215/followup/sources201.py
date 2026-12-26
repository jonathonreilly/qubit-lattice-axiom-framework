"""Diagnostic for profile cost, disclosing a shared bin and pair deletion."""
from math import log
import numpy as np


def profile(y):
    if y <= 1:
        return 1 - .75*y + y*y/3 - y**3/16
    return (25/12 + log(y))/(4*y)


assert abs(profile(1)-25/48)<1.e-13
rng = np.random.default_rng(201)
for n in (8,16,32,64):
    k = np.abs(np.subtract.outer(np.arange(n),np.arange(n)))
    W = np.vectorize(profile)(k*n*n)**2
    assert 1/n <= W.mean() < 1.1/n
    assert np.diag(W).mean()==1
    assert (W*(k>0)).mean()< (profile(n*n))**2
    laws = rng.dirichlet(np.ones(n),size=19)*rng.random((19,1))
    price = np.sqrt(np.einsum('ij,jk,ik->i',laws,W,laws))
    mu = laws.mean(axis=0)
    assert np.linalg.norm(mu) <= 48/25*price.mean()
    assert mu.sum() <= np.sqrt(n)*48/25*price.mean()
print('Selected profile and deletion controls passed')
