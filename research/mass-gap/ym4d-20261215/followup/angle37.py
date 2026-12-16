"""RA37. Finite algebra checks only. Requires NumPy, no simulation."""
import itertools
import numpy as np


def angular():
    # Gauss-Chebyshev of the second kind, normalized for Haar on SU(2).
    theta = np.pi * np.arange(1, 2049) / 2049
    h = 2 / 2049 * np.sin(theta)**2
    for w in (1, 3, 15, 48):
        r = np.exp(-1/w)
        p = (1-r*r) / (1-2*r*np.cos(theta)+r*r)**2
        for j in range(16):
            char = np.sin((j+1)*theta)/np.sin(theta)
            assert abs(h @ (p * char / (j+1)) - r**j) < 2e-11
        assert abs(h @ (p*np.cos(theta)) - r*r) > .01
        # Uniform final density at n >= w.
        assert (1+np.exp(-1))/(1-np.exp(-1))**3 < 6
    print('SU(2) Poisson multipliers j=0..15, w=1,3,15,48 verified by quadrature')


def finite():
    # A two-endpoint sign group acting on a link, with a neutral hidden letter.
    neutral = np.array([[.82, .18], [.18, .82]])
    link = np.array([[.965, .035], [.035, .965]])
    T = np.kron(neutral, link)
    P = np.kron(np.eye(2), np.ones((2, 2)) / 2)
    I = np.eye(4)
    f = np.array([1, -1, -.5, .5])
    diff = f[None, :] - f[:, None]
    power = np.linalg.matrix_power
    def A(s):
        return T*np.exp(s*diff)
    for n in (4, 5, 7):
        tp = np.trace(power(T, n) @ P)
        assert np.trace(power(T, n)) > 1.4*tp
        for w in range(1, min(n, 5)):
            s, r = .13, np.exp(-1/w)
            rho = r*r
            S = P + rho*(I-P)
            L = P + r*(I-P)
            ret = power(T, n-w) @ P
            raw = np.trace(power(A(s), w) @ ret)
            comp = np.eye(4)
            for k in range(w):
                comp = comp @ L @ A(s * rho**(-k)) @ L
            smooth = np.trace(comp @ ret)
            # Independent calculation with explicit common rotations of each edge.
            total = 0
            for steps in itertools.product([1,-1], repeat=w-1):
                weight, h = 1., 1
                prod = A(s)
                for k, sign in enumerate(steps, 1):
                    weight *= (1+sign*rho)/2
                    h *= sign
                    prod = prod @ A(s * h * rho**(-k))
                total += weight*np.trace(prod @ ret)
            assert abs(total - smooth) < 1e-11 and raw <= smooth+1e-12
            ratio = np.trace(power(T, n) @ power(S, n)) / tp
            assert 1 <= ratio <= (1+r**n)**2
            if w > 1:
                naive = np.trace(power(L @ A(s) @ L, w) @ ret)
                assert abs(naive - smooth) > 1e-5
    print('Common rotations, compensating weights and projected return agree in a sign model')
    print('Dropping the gauge projection or the compensation changes the answer')
    # Reusing one base draw changes the exponential cost, even for bounded marks.
    assert np.cosh(5) > np.cosh(1)**5
    print('Five readings of the same bit fail the independent exponential formula')


if __name__ == '__main__':
    angular()
    finite()
