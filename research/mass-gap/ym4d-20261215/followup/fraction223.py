"""FP223 finite checks. Python 3, NumPy, assertions enabled."""
from math import ceil, exp, log, pi, sqrt, tanh
from itertools import product
import numpy as np


def run():
    # X=+1 by sign symmetry. Integrate each one-dimensional shifted Gaussian.
    z, w = np.polynomial.legendre.leggauss(384)
    z, w = 18*z, 18*w
    y, v = np.array(list(product((-1., 1.), repeat=2))).T
    a = y+v
    previous = float("inf")
    for beta in (2., 3., 4., 6.):
        lam = tanh(beta)
        prior = (1+lam*y)*(1+lam*y*v)/4
        def moments(t):
            q = prior*np.exp(-0.5*(z[:, None]-sqrt(t)*a)**2)
            mass = w*q.sum(axis=1)/sqrt(2*pi)
            q /= q.sum(axis=1)[:, None]
            assert abs(mass.sum()-1) < 1e-12
            mean = q@v
            cov = q@(v*a)-(q@a)*mean
            dep = q@(v*y)-(q@y)*mean
            assert abs(mass@mean-lam**2) < 1e-12
            return mass, mean, cov, dep

        mass, mean, _, dep = moments(beta)
        wt, m, cov, other_dep = moments(0.25)
        assert np.max(abs(dep)) < 1e-12
        assert np.max(abs(other_dep)) > 1e-6
        L = mass@((mean-lam**2)**2)
        C = wt@(cov**2)
        assert lam**2*(1-lam**2) <= L+1e-13 <= 1-lam**4+2e-13
        q = (1-lam**2)/2
        assert 0 < C <= 256*exp(16*0.25)*q*q
        assert 0 < 2*C/L < previous
        previous = 2*C/L

        u = 1+ceil(log(1.e-3)/log(lam))
        tau = lam**(u-1)
        # Direct summation in Z of the posterior change and binary KL.
        base = tau*lam**2
        J, pilot = 0., 0.
        for sign in (-1., 1.):
            f = (1+sign*tau*mean)/2
            g = (1+sign*base)/2
            x = (f-g)/g
            J += g*(mass@((1+x)*np.log1p(x)-x))
            conditional = (1+sign*tau*m)/2
            change = sign*tau*cov/(1+sign*tau*m)
            pilot += wt@(conditional*change**2)
        assert abs(J/(tau**2*L/2)-1) < 3e-6
        assert abs(pilot/(tau**2*C)-1) < 3e-6
        assert abs(J/(tau**2*L)-1) > 0.4
    print("FP223 finite controls passed")


if __name__ == "__main__":
    run()
