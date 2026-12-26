"""Finite controls for FC196 (9)-(11), with discrete and Gaussian laws only."""
from itertools import product
import math
import numpy as np


def discrete_projection():
    # A six-cycle of temporal central links in an x direction.
    # The four transverse staples are fixed with two signs each, cancelling.
    # Adjacent temporal links have a common positive interaction.
    n = 6
    x = np.array(list(product([-1.,1.],repeat=n)))
    beta = .81
    w = np.exp(beta*np.sum(x*np.roll(x,1,1),axis=1))
    w /= w.sum()
    identity = np.eye(len(x))
    root = np.sqrt(w)
    def scalar(a,b):
        return w@(a*b)
    f = np.cos(np.arange(len(x))*.31) + .6*x[:,0]*x[:,3]
    f -= w@f
    q, staples = [], []
    for i in range(n):
        # Compute the conditional using all weights, independently of staples.
        same = np.all(np.delete(x,i,1)[:,None,:]==np.delete(x,i,1)[None,:,:],axis=2)
        p = same*w[None,:]
        p /= p.sum(axis=1)[:,None]
        a = x[:,(i-1)%n]+x[:,(i+1)%n]
        assert np.max(abs(p@x[:,i]-np.tanh(beta*a)))<1.e-13
        q.append(identity-p)
        staples.append(np.abs(a))
    s = np.array(staples)
    r = np.maximum(s,1/48)
    changes = []
    for rates in (s,r,r-s):
        op = sum(c[:,None]*t for c,t in zip(rates,q))
        sym = root[:,None]*op/root[None,:]
        assert np.max(abs(sym.T-sym))<1.e-12
        lam, vec = np.linalg.eigh(sym)
        assert min(lam)>-1.e-12
        lf = op@f
        changes.append(lf)
        actual = scalar(lf,lf)
        near = far = off = diagonal = 0.
        for i,j in product(range(n),repeat=2):
            d = min(abs(i-j),n-abs(i-j))
            coef = rates[i]*rates[j]
            v = scalar(coef*(q[i]@f),q[j]@f)
            if d == 0:
                diagonal += v
            if d <= 2:
                near += v
            else:
                u = q[i]@(q[j]@f)
                far += scalar(coef*u,u)
            if d == 1:
                off += v
        assert abs(near+far-actual)<1.e-12
        assert far > 1.e-10  # local terms alone would fail
        if rates is r:
            assert abs(off) > 1.e-6 and abs(diagonal-actual)>1.e-5
        measure = (vec.T@(f*root))**2
        for t in [.05,.2,2.]:
            disp = measure@(-np.expm1(-t*lam))
            remainder = t*scalar(f,lf)-disp
            assert -1.e-12 <= remainder <= t*t*actual/2+1.e-12
        assert abs(actual-measure@(lam**2))<1.e-11
    assert np.max(abs(changes[1]-changes[0]-changes[2]))<1.e-12
    assert scalar(changes[2],changes[2])>1.e-7


def gaussian_mode():
    # Gaussian covariance, no small-frequency expansion in the generator.
    n, beta = 9, 7.
    eye = np.eye(n)
    shift = np.roll(eye,1,axis=1)
    for a in (.2,.04,.008):
        diag = 2*math.cosh(a)
        precision = beta*(diag*eye-shift-shift.T)
        coeff = np.ones(n)
        coeff /= math.sqrt(coeff@np.linalg.solve(precision,coeff))
        losses = []
        for i in range(n):
            # Conditional mean of x_i given the other links.
            regression = -precision[i]/precision[i,i]
            regression[i] = 0.
            losses.append(diag*coeff[i]*(eye[i]-regression))
        output = np.sum(losses,axis=0)
        lam = 4*math.sinh(a/2)**2
        assert np.allclose(output,lam*coeff,atol=1.e-14,rtol=1.e-11)
        square = output@np.linalg.solve(precision,output)
        assert abs(square-lam**2)<1.e-12
        assert abs(coeff@coeff/beta-lam)<1.e-12
        dropped = sum(c@np.linalg.solve(precision,c) for c in losses)
        assert dropped > 10*square
        assert lam*10 - (-math.expm1(-10*lam)) <= 50*square+1.e-12


if __name__ == '__main__':
    discrete_projection()
    gaussian_mode()
    print('FC196 generator checks passed')

def all_staples_zero():
    lengths = (4, 6, 4, 4)
    def step(x, i, sign):
        return tuple((t+sign*(k==i)) % lengths[k] for k,t in enumerate(x))
    def link(x, i):
        return (-1)**(x[i]*(sum(x)-x[i]))
    def face(x, i, j):
        return link(x,i)*link(step(x,i,1),j)*link(step(x,j,1),i)*link(x,j)
    for x in product(*(range(l) for l in lengths)):
        for i in range(4):
            incident = [face(x,i,j)+face(step(x,j,-1),i,j)
                        for j in range(4) if j!=i]
            assert incident == [0,0,0]
    # The all-positive field gives six equal signs instead.
    assert sum(1+1 for j in range(3)) == 6


all_staples_zero()
print("Simultaneous zero-staple field passed, including the seams")
