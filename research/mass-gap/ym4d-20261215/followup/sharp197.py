"""SH197 finite comparisons. No claim of Wilson simulation."""
from decimal import Decimal as D, getcontext
import numpy as np
getcontext().prec = 120


def projection():
    # Common subspace residuals with one additional inverse power on subtraction.
    for a in [10, 40, 100]:
        r = a**-2
        u = np.array([r, 0.])
        w = np.array([r, r/a])
        assert np.linalg.norm(w-u) <= r/a * (1+1e-13)
        assert np.linalg.norm(w+u) > 10*r/a   # independent sign choice fails
        f = np.array([1., -1., 0., 0.])
        b = np.array([.6, .6, -.2, -.2])
        cond = np.array([0., 0., 0., 0.])
        assert (b*f-b*b/2).mean() <= (cond*cond).mean()/2
        good = np.array([.5, .5, -.25, -.25])
        x = np.array([1., 0., 0., -.5])
        assert (good*x-good*good/2).mean() == (good*good).mean()/2
        assert (good*x).mean() > (good*good).mean()/2


def dilation():
    # Unit masses on a time axis give an exact homogeneous Green-kernel check.
    k = D(5)
    var = D('.8')
    def joint(c):
        v = (1+var)**2 - c*c
        return 1/(v*v.sqrt())
    for j in [3, 5, 7, 9]:
        a = D(10)**j
        c = a**2/(k*a)**4
        d = a**2/(k*a+1)**4
        u = (joint(c)-joint(0))*a**4
        f = (joint(c)-joint(d))*a**5/2
        assert abs(u*(1+var)**5*k**8-D('1.5')) < 1/a
        # Taylor gives 1-(1+x)^-8 = 8x-36x²+120x³+O(x⁴).
        # The first finite-a correction is -27/(k*a), larger than 4/a.
        assert abs(f*(1+var)**5*k**9-6+27/(k*a)) < 5/(a*a)
        assert abs((joint(c)-joint(d))*a**5*(1+var)**5*k**9-6) > 5


def late():
    # A spectral component with a very small initial weight survives.
    for weight in [1.e-10, 1.e-60]:
        e = np.array([1., 1.e-5])
        def ratio(n):
            z = np.log([1., weight])-n*e
            p = np.exp(z-z.max())
            return (p@np.exp(-2*e))/p.sum()
        q = [ratio(n) for n in [1., 10., 100., 500., 10000.]]
        assert min(np.diff(q)) >= -1.e-14
        assert q[0] < .2 and q[-1] > .9999


if __name__ == '__main__':
    projection()
    dilation()
    late()
    print('SH197 common residual, penalty, dilated radial witness and late waits passed')
