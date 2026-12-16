"""TW37 finite algebra and scale diagnostics. No sampling of the Wilson law."""
import math
import numpy as np
from scipy.integrate import quad

I = np.array([1., 0., 0., 0.])
rng = np.random.default_rng(3707)


def mul(a, b):
    return np.r_[a[0]*b[0] - a[1:]@b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def inv(a):
    return a*np.array([1, -1, -1, -1])


def gen(t):
    h = rng.normal(size=3)
    return np.r_[math.cos(t), math.sin(t)*h/np.linalg.norm(h)]


def power(q, s):
    l = np.linalg.norm(q[1:])
    axis = q[1:]/l if l else np.array([0., 1., 0.])
    w = s*math.atan2(l, q[0])
    return np.r_[math.cos(w), math.sin(w)*axis]


def face(v):
    return mul(mul(v[0], v[1]), mul(inv(v[2]), inv(v[3])))


def gauge(v, g):
    return np.array([sign*mul(mul(g[i], ve), inv(g[j]))
                     for ve, (i,j,sign) in zip(v, [(0,1,-1), (1,2,1),
                                                   (3,2,-1), (0,3,1)])])


def test():
    norm = np.linalg.norm
    bad = False
    for k in range(72):
        t = 2.0**(-(k%13))
        u = np.array([gen(float(v)) for v in rng.uniform(0, 2.8, 4)])
        v = np.array([mul(gen(t*.7), z) for z in u])
        g = np.array([s*gen(t) for s in (1,-1,-1,1)])
        gu, gv = gauge(u, g), gauge(v, g)
        assert norm(face(gu)-mul(mul(g[0],face(u)),inv(g[0]))) < 2e-14
        assert abs(face(gv)[0]-face(v)[0]) < 2e-14
        a = np.array([mul(x,inv(y)) for x,y in zip(gu,u)])
        naive = np.array([mul(x,y) for x,y in zip(a,v)])
        bad |= abs(face(naive)[0]-face(v)[0]) > 1e-3
        for s in (0., .13, .5, .9, 1.):
            mid = np.array([mul(power(x,s), y) for x,y in zip(a,v)])
            left = norm(face(mid)-face(v)-s*(face(gu)-face(u)))
            da = sum(norm(x-I) for x in a)
            dv = sum(norm(x-y) for x,y in zip(v,u))
            assert left <= 8*(da*da+da*dv)+2e-14
        flat = np.array([mul(x, inv(y)) for x,y in zip(gv, gv)])
        assert norm(flat-np.tile(I,(4,1))) < 2e-14
    assert bad and norm(power(-I,.5)-np.array([0.,0.,1.,0.])) < 1e-14
    print("72 noncommuting plaquettes: interpolation and final conjugation verified")
    print("Ending with reference multiplication alone fails the trace test")

    # E min(1,(s/|G|)^4)/s^3 by rescaling the two radial pieces.
    def radial(s):
        return math.sqrt(2/math.pi)*(
            quad(lambda x: x*x*math.exp(-.5*(s*x)**2), 0., 1.)[0] +
            quad(lambda x: math.exp(-.5*(s/x)**2), 0., 1.)[0])
    limit = math.sqrt(2/math.pi)*4/3
    vals = [radial(s) for s in (1., .1, .01, .001)]
    assert all(0 < a < b for a,b in zip(vals, vals[1:]+[limit]))
    assert limit-vals[-1] < .002
    print("Radial cost divided by s^3:", *(round(v, 5) for v in vals))

    for k in (4, 8, 16, 32):
        beta = k**12
        r = k**3
        radius = k**4
        assert r**4 == beta == radius**3
        assert r*r + beta//(r*r) == 2*math.isqrt(beta)
        # The old action-scale lower bound is compatible with a gapless charge.
        n = k**5
        assert (r+1)*513/(n*beta) < 1e-3
    print("Scale balance and slow-charge control passed")


if __name__ == "__main__":
    test()
