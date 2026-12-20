"""GUIDE only (floating point). Radial integrals I(a,b) = int_0^inf rho^a (1+rho^2)^(-b) drho by the
substitution rho = tan(theta), composite Simpson; compared with the closed forms used in check 2517."""
import numpy as np
def I(a, b, n=200001):
    th = np.linspace(0.0, np.pi/2, n)
    f = np.sin(th)**a * np.cos(th)**(2*b - a - 2)
    h = th[1] - th[0]
    return h/3.0 * (f[0] + f[-1] + 4*f[1:-1:2].sum() + 2*f[2:-1:2].sum())
pi = np.pi
rows = [("I(2,4)", I(2,4), pi/32), ("I(4,5)", I(4,5), 3*pi/256), ("I(6,6)", I(6,6), 3*pi/512),
        ("I(2,6)", I(2,6), 7*pi/512), ("I(4,6)", I(4,6), 3*pi/512)]
for name, num, exact in rows:
    print("%-7s numeric %.12f  closed form %.12f  diff %.1e" % (name, num, exact, abs(num-exact)))
N = I(2,4)
print("E n_i^2      = %.10f (1/8  = %.10f)" % (I(4,5)/N/3, 1/8))
print("E n_i^4      = %.10f (3/80 = %.10f)" % (I(6,6)/N/5, 3/80))
print("E n_i^2n_j^2 = %.10f (1/80 = %.10f)" % (I(6,6)/N/15, 1/80))
print("E n_4^4      = %.10f (7/16 = %.10f)" % (I(2,6)/N, 7/16))
print("E n_i^2n_4^2 = %.10f (1/16 = %.10f)" % (I(4,6)/N/3, 1/16))
print("bracket      = %.10f (6/5)" % (2 - 4*2*(I(4,5)/N/3) + 4*(2*I(6,6)/N/5 - 2*I(6,6)/N/15)))
