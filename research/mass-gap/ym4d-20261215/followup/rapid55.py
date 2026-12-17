"""RP55. Compare direct mixed scalar kernels to contour jumps, both directions."""
import math
import numpy as np

# Two zero-sum pairs of point marks in the wedge. Their differences control
# the massless infrared endpoint. dp/(2E) gives half the rapidity density.
left = [(1.4, -.21, 1), (1.8, .22, -1)]
right = [(1.1, .43, .7j), (1.9, -.17, -.7j)]
pairs = [(t+u, y-x, a.conjugate()*b/2)
         for t, x, a in left for u, y, b in right]
rt = math.sqrt(2)
pi = math.pi


def axial(E, p):
    return sum(c*np.exp(-A*E+1j*X*p) for A, X, c in pairs)


def cross(E, p, s):
    # s=+1 gives SJ(left) against right. s=-1 conjugates the reversed pair.
    return sum(c*np.exp((-(A-s*X)*E+1j*s*(A+s*X)*p)/rt)
               for A, X, c in pairs)


def grid(a, b):
    nodes, weights = np.polynomial.legendre.leggauss(32)
    bins = math.ceil((b-a)*4)
    h = (b-a)/bins
    return ((a+h*(np.arange(bins)[:, None]+(nodes+1)/2)).ravel(),
            np.tile(weights*h/2, bins))


def test(m):
    if m:
        b = math.asinh(55/m)
        t, weights = grid(-b, b)
        energy, momentum = m*np.cosh(t), m*np.sinh(t)
    else:
        t, weights = grid(-31, math.log(55))
        momentum = np.r_[-np.exp(t), np.exp(t)]
        energy = np.abs(momentum)
        weights = np.tile(weights, 2)
    q = energy**2+momentum**2
    data = {s: weights*cross(energy, momentum, s) for s in (-1, 1)}
    errs = np.zeros(4)
    for p0 in [-.49, .63]+([0.] if m >= .1 else []):
        E0 = math.hypot(m, p0)

        def shift(y):
            c, d = math.cos(y), 1j*math.sin(y)
            return E0*c+p0*d, p0*c+E0*d

        for direction in (-1, 1):
            for count in range(8):
                y = direction*(count*pi/2+.27)
                E, p = shift(y)
                Q, z = E*E+p*p, 2*E*p
                direct = axial(E, p)
                principal = sum(np.sum(data[s]*Q/(q-s*1j*z))
                                for s in (-1, 1))/pi
                jumps = np.zeros(4, dtype=complex)
                for j in range(count):
                    a, b = shift(y-direction*(2*j+1)*pi/4)
                    s = -direction*(-1)**j
                    h, k = cross(a, b, s), cross(a, -b, s)
                    rev = cross(a, b, -s)+cross(a, -b, -s)
                    jumps += (-1)**j*np.array([h+k, -h-k, h, rev])
                errs = np.maximum(errs, np.abs(principal+jumps-direct))
    print(f"mass {m:g}  max error {errs[0]:.3g}  wrong sign {errs[1]:.3g}"
          f"  one pole {errs[2]:.3g}  wrong cross {errs[3]:.3g}")
    assert errs[0] < 2e-10 and min(errs[1:]) > 1e-3


for mass in (.7, .12, 1e-8, 0.):
    test(mass)
