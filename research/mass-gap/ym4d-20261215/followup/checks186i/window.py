"""Check SW186i's signed cutoff average on a pinned Gaussian chain."""
from math import pi
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_legendre


def weights(eig, m, q):
    """Integrate a polynomial exactly in degree on each spectral interval."""
    x, w = roots_legendre(((2*m-1)*q+2)//2)

    def integrate(a, b):
        t = a[:,None] + .5*(b-a)[:,None]*(1+x)
        # F_m from the squared modulus of a finite geometric sum.
        angles = 2*np.arcsin(np.sqrt(t))
        feature = sum(np.exp(1j*j*angles) for j in range(m))/m
        base = m*m*t*abs(feature)**4
        return .5*(b-a)*(base**q @ w)

    left, right = 1/(32*m*m), 32/(m*m)
    grid = np.sort(np.r_[0., eig, left, right, 1.])
    raw = integrate(grid[:-1], grid[1:])
    keep = (grid[:-1] >= left) & (grid[1:] <= right)
    mass = raw.sum()
    tail = raw[~keep].sum()/mass
    assert abs(integrate(np.array([0.]), np.array([1.]))[0]/mass - 1) < 1.e-10
    return grid[:-1], raw/mass, np.where(keep,raw,0.)/(mass*(1-tail)), tail


def chain(m, q):
    degree = (2*m-1)*q+1
    R = 3*degree + 2
    n = 4*R
    j = np.arange(1, n)
    # The whitened coordinates of X and of its single-site scores.
    modes = np.sqrt(2/n)*np.sin(pi/n*np.outer(j,j))
    freq = 2*np.sin(pi*j/(2*n))
    x = modes/freq
    score = modes*freq
    u = x[0]
    v = x[R-1]/R - x[2*R-1]/(2*R)
    target = 1/(2*R)
    assert abs(v @ v-target) < 1.e-13
    assert (u @ (x[R-1]/R)-target)/target > .49
    ident = np.eye(n-1)
    even, odd = [ident - .5*z.T @ z for z in (score[1::2],score[::2])]
    for name, scan in [("one colour",(even+odd)/2), ("ordered",even@odd@even)]:
        eig, vec = eigh(ident-scan)
        assert eig.min() > -1.e-11 and eig.max() < 1+1.e-11
        eig = np.clip(eig,0,1)
        signed = (vec.T @ u)*(vec.T @ v)
        grid, orig, cut, tail = weights(eig,m,q)
        cumulative = np.r_[0.,np.cumsum(signed)][np.searchsorted(eig,grid,side="right")]
        full_error = abs(cumulative @ orig/target - 1)
        cut_error = abs(cumulative @ cut/target - 1)
        # A too-long propagation need not preserve the pairing.
        late = signed @ (1-eig)**(n*n)
        assert full_error < 1.e-9 and abs(late/target - 1) > .1
        assert cut_error <= 1.e-9 + 2*tail*np.linalg.norm(u)/np.linalg.norm(v)
        print(name, "size", n, "degree", degree, "tail", tail, "relative errors",
              full_error, cut_error, "long power", abs(late/target-1))


if __name__ == "__main__":
    chain(7,3)
    chain(9,4)
