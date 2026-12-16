"""W37 finite diagnostic. No Wilson dynamics simulated."""
import math
import numpy as np
from scipy.special import ive
from scipy.linalg import expm


def check():
    # C=4, h=1/2, c=1/4, t=1/8. Overlap divided by the visible norm squared.
    h, c, C, t = .5, .25, 4., .125
    unit = np.array([1., 1.]) / math.sqrt(2.)
    sign = np.array([1., -1.]) / math.sqrt(2.)
    proj = np.outer(sign, sign)
    generator = h*proj + np.diag([6/c, 3/c])
    exact = sign @ expm(-t*generator) @ unit
    previous = math.inf
    for m in [16, 64, 256, 1024]:
        p = 2 * math.ceil(C*m*math.log(m)/2)
        b = np.array([c*m, 2*c*m])
        ratios = ive(2, b)/ive(1, b)
        q = np.eye(2) + math.expm1(-h/(2*m))*proj
        block = q @ np.diag(ratios**4) @ q
        signal = sign @ np.linalg.matrix_power(block, round(m*t)) @ unit
        flat = sign @ np.linalg.matrix_power(ratios[0]**4 * (q @ q), round(m*t)) @ unit
        # Single-link HS squared via sum of the complete character expansion
        # compared with the normalized density integral.
        idx = np.arange(1, 4097)[:,None]
        hs = np.sum((idx*ive(idx,b)/ive(1,b))**2, axis=0)
        hs_integral = (ive(1,2*b)/b) / (2*ive(1,b)/b)**2
        np.testing.assert_allclose(hs, hs_integral, rtol=1e-11)
        visible_bound = 2*np.sum(np.expm1(3.*m**6*np.log1p((hs_integral-1)*ratios**(p-2))))
        assert abs(flat) < 1e-12 < abs(signal)
        assert abs(exact-signal) < previous
        previous = abs(exact-signal)
        print(f"m={m:4d}  signed={signal:.9f}  flat={flat:.2e}  visible trace bound approx {visible_bound:.3e}")
    print(f"limiting signed overlap / v = {exact:.9f}")
    assert previous < .0005


if __name__ == "__main__":
    check()


def multiple():
    from itertools import product
    from functools import reduce
    c, t = .25, .125
    def tensor(items):
        return reduce(np.kron, items)
    one = np.array([1.,1.])/math.sqrt(2)
    z = np.array([1.,-1.])/math.sqrt(2)
    odd = np.outer(z,z)
    for first in (0,1):
        js = list(range(first,6))
        dim = 2**len(js)
        zs = np.array(list(product([1.,-1.],repeat=len(js))))
        w = 2.**(-3-np.array(js))
        d = .75+zs@w
        h = 2.**(-np.array(js))
        normed = np.ones(dim)/math.sqrt(dim)
        previous = math.inf
        for m in (64,256,1024):
            if first==0:
                h[0]=1/math.sqrt(math.log(m))
            q = tensor([np.eye(2)+math.expm1(-e/(2*m))*odd for e in h])
            b = c*m/d
            block = q @ np.diag((ive(2,b)/ive(1,b))**4) @ q
            cut = np.linalg.matrix_power(block, round(t*m))
            signal = (zs.T @ cut @ normed)/math.sqrt(dim)
            assert np.all(signal<0)
            exact = math.exp(-4.5*t/c)*tensor([expm(-t*(e*odd+6*u/c*np.diag([1.,-1.]))) for e,u in zip(h,w)])
            err = np.linalg.norm(cut-exact,2)
            assert err<previous
            previous=err
            truncated = d-zs[:,np.array(js)>2]@w[np.array(js)>2]
            b0 = c*m/truncated
            cut0 = q @ np.diag((ive(2,b0)/ive(1,b0))**4) @ q
            for r in (1,round(t*m),m,100*m):
                assert np.linalg.norm(np.linalg.matrix_power(block,r)-np.linalg.matrix_power(cut0,r),2)<=2*sum(w[np.array(js)>2])
        print("block signs",js,"all singleton overlaps negative, last norm error",format(previous,'.5g'))
    # Bound the dimension-free tails and linearized inverse difference.
    for ell in (1,2,4,8):
        for b in (.5,2,8,32,128):
            r = ive(ell+1,b)/ive(ell,b)
            dr = (1-r*r)-(2*ell+1)*r/b
            assert 0<b*dr<1-r
    energies = 2.**(-np.arange(1,100))
    for t in (1.,8.,128.,2.**18):
        co = lambda s: np.dot(energies**2, np.exp(-s*energies))
        assert .1<t*t*co(t)<2
        print("T",int(t),"T^2 times tail",format(t*t*co(t),'.5g'),"fixed-increment ratio",format(co(t+1)/co(t),'.8f'))
    assert co(t+1)/co(t)>.9999


if __name__ == "__main__":
    multiple()
