"""Finite controls for the MW197 transfer and asymptotic substitutions."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q

def mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]

def power(a, n):
    m = [[1, 0], [0, 1]]
    for _ in range(n):
        m = mul(m, a)
    return m

def trace(a):
    return a[0][0]+a[1][1]

def strip():
    # The trailing strip has positive length. The marked slab is asymmetric.
    W = [[2, 1], [3, 5]]
    T = [[4, 1], [1, 3]]
    B = mul(W, list(zip(*W)))
    ell, K = 3, 4
    M = K*ell
    for n in (17, 23, 47, 101):
        q, e = divmod(n, 2*ell)
        lhs = trace(mul(power(B, q), power(T, e)))
        marked = trace(power(B, K//2))
        assert lhs**M <= marked**(2*q*ell)*trace(power(T, M))**e
        assert lhs**M > marked**(2*q*ell)  # Unpriced blank length.
    widths = (17, 23, 47, 101)
    alpha = Q(1)
    for n in widths:
        alpha *= Q(n-n%(2*ell), n)
    assert alpha > Q(1, 16) and alpha != Q(12, 17)**4

def radial():
    # A fixed spatial offset and inward time shift keep all Green derivatives
    # away from their singularity. Evaluate the analytic radial formula.
    getcontext().prec = 180
    v, c0 = D('.75'), D('.11')
    def B(t):
        r2 = (t+3)**2+5
        c = c0*(1/r2**2-2/r2**3)
        z = (1+v)**2-c*c
        return 1/(z*z.sqrt())-1/(1+v)**3
    a = D('1.5')*c0*c0/(1+v)**5
    for n in (5, 8, 11):
        t = D(10)**n
        ratio = t**10*(B(t)-2*B(t+1)+B(t+2))/(4*a)
        assert abs(ratio-18) < 1000/t
        assert abs(ratio-72) > 50  # Missing the half on each arm.
    # The exponent on J in the pressure difference, then its squared cost
    # divided by the number of signs. Here b is a separate variable.
    N = (Q(6), -3-Q(2, 3))
    R = (Q(-18), Q(0))
    assert tuple(2*x-y for x, y in zip(R, N)) == (-42, Q(11, 3))
    assert Q(1,3)+Q(1,3)-1 == -Q(1,3)

if __name__ == '__main__':
    strip()
    radial()
    print('MW197 unequal strip, grid exponents and radial second difference passed')
