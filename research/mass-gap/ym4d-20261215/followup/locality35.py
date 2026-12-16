"""LI35. Enumerate two sign arrays with a common or a private gapped bit."""
import itertools
import math
import numpy as np

def test(n, common, rho):
    z = np.array(list(itertools.product([-1.,1.], repeat=1 if common else n)))
    a = z[:,[0]*n] if common else z
    w = len(z)
    r = np.prod((1 + rho*z[:,None]*z[None,:])/2,axis=-1)
    eig, vec = np.linalg.eigh(r)
    en = -np.log(eig)
    omega = np.ones(w)/math.sqrt(w)
    band = np.isclose(en, -math.log(rho))
    cutoff = vec[:,band]@vec[:,band].T
    h = 0.
    for i in range(n):
        eq = np.all(a[:,None,:i]==a[None,:,:i],axis=-1)
        p = (eq@a[:,i])/np.sum(eq,axis=1)
        f = a[:,i]
        b = f@cutoff@f/w
        d = abs(p@cutoff@f/w)
        h += 0.5*rho**2*max(b-d,0)**4
        # Finite Fourier series on the exact integer frequency grid.
        modes = np.rint(en / -math.log(rho)).astype(int)
        coeff = []; raw = []
        for phase in 2*np.pi*np.arange(2*n+1)/(2*n+1):
            ut = (vec*np.exp(1j*phase*modes))@vec.T
            ft = ut@np.diag(f)@ut.conj().T
            comm = np.diag(p)@ft-ft@np.diag(p)
            raw.append(omega@comm@omega)
            coeff.append(np.exp(-1j*phase)*(omega@comm@omega))
        assert abs(abs(np.mean(coeff))-d) < 1e-11
        assert abs(np.sum(raw)) < 1e-10
    info = np.sum(r*np.log(w*r))/w
    assert h <= info + 1e-12 and info <= math.log(np.trace(r@r))+1e-12
    if common:
        assert n*0.5*rho**2 > info  # false inference if every d_i is dropped
    print('shared' if common else 'private', n, 'lower, information, log heat',
          *(round(float(x),6) for x in (h,info,math.log(np.trace(r@r)))))

for flag in (False, True):
    test(4,flag,.37)
