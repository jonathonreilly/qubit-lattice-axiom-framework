"""DG35: compute projection tails by matrix inversion on finite products."""
import numpy as np
from itertools import product
from math import comb

def basis(n):
    x = np.array(list(product([-1.,1.],repeat=n)))
    mask = np.array(list(product([False,True],repeat=n)))
    f = np.array([x[:,i].prod(axis=1) for i in mask]).T
    return x, mask.sum(1), f

def high_norm(h, test, F):
    # Norm of f -> E_Haar test*f on the Haar-high span in L²(h).
    gram = F.T@(h[:,None]*F)/len(h)
    coeff = F.T@test/len(h)
    return coeff@np.linalg.solve(gram,coeff)

x, degree, F = basis(5)
bias = np.array([[.19,.31,.18,.16,.30],[-.1,-.22,.26,-.3,-.2],
                 [.2,-.34,-.1,.17,.1]])
h = (1+x[:,None,:]*bias[None,:,:]).prod(2).T
weights = np.array([.4,.25,.35])
mean = weights@h
for k in range(1,6):
    Q = F[:,degree>=k]
    values = []
    for a,b in zip(h,bias):
        mass = np.array([1.])
        for d in b:
            mass = np.convolve(mass,[1-d*d,d*d])
        v = high_norm(a,a,Q)
        assert abs(mass[k:].sum()-v)<1e-12
        wrong = high_norm(np.ones_like(a),a,Q)
        if k < 5:
            assert wrong > v + 1e-10
        else:
            assert abs(wrong-v) < 1e-12  # only the top parity survives
        actual = high_norm(mean,a,Q)
        upper = weights@np.array([high_norm(z,a,Q) for z in h])
        assert actual<=upper+1e-12
        values.append((actual,upper))
    hsnorm,bound = weights@np.array(values)
    assert hsnorm < bound if k < 5 else abs(hsnorm-bound)<1e-12
    print(k,'mixture HS squared, averaged bound',
          *(round(float(s),10) for s in (hsnorm,bound)))

# Verify the coefficient envelopes in DG35 (2), including the infinite tail.
def B(x):
    return (1+x)/(1-x)**3-1

x=1./12
assert B(x)<6*x and 2*(B(2*x*x)-B(x*x))<32*x*x
for r,k in product(range(1,8),range(1,9)):
    poly=np.array([1],dtype=object)
    for j in range(r):
        poly=np.convolve(poly,np.array([(l+1)**2 for l in range(k)],dtype=object))[:k]
    assert sum(poly)<=comb(4*r+k-1,k-1)
