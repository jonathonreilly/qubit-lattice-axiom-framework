"""CF28D independent finite identities, no sampled Wilson fields."""
from functools import reduce
import math
import numpy as np
from scipy.optimize import brentq


def mul(x, y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:],y[1:])]


def prod(row):
    return reduce(mul,row)


def inv(x):
    return x*[1,-1,-1,-1]


def unit(x):
    return x/np.linalg.norm(x)


def expq(v):
    r = np.linalg.norm(v)
    return np.r_[math.cos(r), np.sinc(r/math.pi)*v]


def step(edges, s, kind):
    result = []
    for j,q in enumerate(edges):
        staple = inv(prod(edges[j+1:]+edges[:j]))
        if kind == 'projected':
            result.append(unit(q+s*staple))
        else:
            result.append(mul(expq(s*mul(staple,inv(q))[1:]),q))
    return result


def formula(t,s,kind):
    return t-4*(math.atan2(s*math.sin(t),1+s*math.cos(t))
                if kind == 'projected' else s*math.sin(t))


def test():
    rng = np.random.default_rng(28)
    for kind in ['projected','exponential']:
        errs = []
        for _ in range(30):
            q = [unit(rng.normal(size=4)) for _ in range(4)]
            p = prod(q)
            t = math.acos(p[0])
            for s in [.01,.07,.5]:
                pred = expq(unit(p[1:])*formula(t,s,kind))
                errs.append(np.linalg.norm(pred-prod(step(q,s,kind))))
        assert max(errs) < 1e-13
        root = brentq(lambda t:formula(t,.5,kind),.01,math.pi)
        q = [expq(np.array([root,0,0]))]+[np.array([1.,0,0,0])]*3
        z = step(q,.5,kind)
        assert np.linalg.norm(prod(z)-[1,0,0,0]) < 1e-11
        assert np.linalg.norm(np.array(z)-step(z,.5,kind)) < 1e-11
        assert np.linalg.norm(np.array(q)-z) > .1
        print(kind,'maximum residual %.3g, nonflat preimage %.9f' % (max(errs),root))
    n = 15
    d = abs(np.arange(n)[:,None]-np.arange(n)[None,:])
    d = np.minimum(d,n-d)
    b = rng.normal(size=(n,n))*(d<=1)
    def norm(z):
        return max((abs(z)*np.exp(d)).sum(axis=i).max() for i in [0,1])
    x = .37*b/norm(b)
    k = np.linalg.inv(np.eye(n)+x)
    assert norm(k) <= 1/(1-norm(x))
    print('weighted inverse %.7f <= %.7f' % (norm(k),1/(1-norm(x))))


if __name__ == '__main__':
    test()
