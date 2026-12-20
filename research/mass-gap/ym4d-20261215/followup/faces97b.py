"""Exact algebra checks for the three-direction vacuum test and its two-axis control.

Standard library only. The separable row example tests face polarization only.
The discrete smears test resolvent factors only. No simulation or test of Wilson
scaling, support density, or existence of the imported plane limits.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def chebyshev(n, x):
    a, b = F(1), x
    for _ in range(abs(n)):
        a, b = b, 2*x*b-a
    return a


def kernel(lam, x):
    return (x-lam)/(1-2*lam*x+lam**2)


def transfer():
    # x=cos(q), q of period N. Sum raw Fourier coefficients in complete
    # periods instead of multiplying the advertised rational expression.
    angles = [(F(-1), 2), (F(-1, 2), 3), (F(0), 4), (F(1, 2), 6), (F(1), 1)]
    lambdas = [F(0), F(1, 7), F(1, 4), F(9, 10)]
    for lam in lambdas:
        for x, n in angles:
            direct = sum(lam**(i-1)*chebyshev(i, x) for i in range(1, n+1))/(1-lam**n)
            require(direct == kernel(lam, x), 'transfer Fourier series')
            dx = 1-2*lam*x+lam**2
            require(dx >= (1-x)*(1+lam)**2/2, 'denominator floor')
            if x <= 0 and lam > 0 and 4*lam*(1-x)/2 <= (1-lam)**2:
                require(lam**2-4*lam+1 >= 0, 'cone bound')
            for y, _ in angles:
                dy = 1-2*lam*y+lam**2
                require((direct-kernel(lam, y))*dx*dy == (x-y)*(1-lam**2),
                        'two-angle subtraction')
    require(4*F(9, 10)*F(1, 2) > (1-F(9, 10))**2, 'slow pole at a high angle')
    # A finite six-angle transform includes all aliases at 6j+1 and 6j-1.
    xs = [chebyshev(i, F(1, 2)) for i in range(6)]
    weights = [F(2), F(3), F(1), F(2)]
    first = sum(v*(1+l**4)/(1-l**6) for l, v in zip(lambdas, weights))
    wrong = sum(v*l*(1+l**4)/(1-l**6) for l, v in zip(lambdas, weights))
    for sign, offset in product([-1, 1], [10**4, 10**80]):
        raw = [offset+2*sign*sum(v*kernel(l, x) for l, v in zip(lambdas, weights)) for x in xs]
        recovered = sign*sum(x*g for x, g in zip(xs, raw))/6
        require(recovered == first, 'first harmonic with contact')
        require(-recovered != first and recovered != wrong and recovered != sum(weights),
                'wrong parity, extra step and missing aliases must fail')
    # Opposite parities can cancel the two-angle difference exactly.
    def delta(lam):
        return kernel(lam, F(0))-kernel(lam, F(-1))
    ratio = delta(F(0))/delta(F(1, 4))
    require(delta(F(0))-ratio*delta(F(1, 4)) == 0 and ratio > 0, 'mixed parity')
    print('Fourier series, difference, cone and contact cancellation exact')
    print('Rejected extra transfer step, wrong sign, deleted aliases and mixed positivity')


def faces():
    # Tensor product exponential covariance. No crossed-axis cone is asserted.
    rho = (F(1, 2), F(1, 3), F(2, 5))
    w = 4
    original = {(0, 1, 2): F(3), (1, 2, 3): F(-2), (2, 0, 4): F(1)}
    def reflect(x, mask):
        return tuple(w-v if flip else v for v, flip in zip(x, mask))
    masks = list(product((0, 1), repeat=3))
    parts = []
    for parity in masks:
        f = {}
        for mask in masks:
            fac = F((-1)**sum(i*j for i, j in zip(mask, parity)), len(masks))
            for x, value in original.items():
                z = reflect(x, mask)
                f[z] = f.get(z, F(0))+fac*value
        parts.append(f)
    for j in range(3):
        def face(f, wall):
            total = F(0)
            for x, a in f.items():
                for y, b in f.items():
                    coeff = a*b
                    for i, base in enumerate(rho):
                        coord = 2*wall-x[i] if i == j else x[i]
                        coeff *= base**abs(coord-y[i])
                    total += coeff
            return total
        lhs = sum(face(piece, 0) for piece in parts)
        lo, hi = face(original, 0), face(original, w)
        require(2*lhs == lo+hi and lhs > 0, 'face sum')
        require(lhs != lo, 'one-face shortcut must fail')
    print('Eight parity pieces recover half the opposite-face sum on each axis')
    print('Rejected one-face substitution')


def smears():
    # Symmetric discrete eta with Laplace variable z=exp(-omega) and
    # cos(p)=3/5. Direct pair sum vs the two factored multipliers.
    eta = {-2: F(1, 6), -1: F(1, 3), 1: F(1, 3), 2: F(1, 6)}
    z, x, d = F(1, 3), F(3, 5), 7
    pairs = [(s, t, a*b) for s, a in eta.items() for t, b in eta.items()]
    time = sum(v*chebyshev(s-t, x)*z**d for s, t, v in pairs)
    cross = sum(v*z**(d-s-t) for s, t, v in pairs)
    require(time == z**d*sum(a*chebyshev(s, x) for s, a in eta.items())**2, 'time factor')
    require(cross == z**d*sum(a*z**(-s) for s, a in eta.items())**2, 'cross factor')
    require(time != cross, 'Fourier/Laplace substitution must fail')
    # Integrate powers of U=2X-1, X uniform on [0,1], by the binomial formula.
    # Center the unscaled Gaussian expectation before multiplying by exp(v t).
    v, c, order = F(7, 3), F(4, 5), 12
    def moment(j):
        return sum(F(comb(j, k)*2**k*(-1)**(j-k), k+1) for k in range(j+1))
    centered = [sum(comb(j, k)*(-v)**(j-k)*(-c)**k*moment(k) for k in range(1, j+1))
                / F(factorial(j)) for j in range(order+1)]
    restored = [sum(centered[k]*v**(j-k)/factorial(j-k) for k in range(j+1))
                for j in range(order+1)]
    for j, coeff in enumerate(restored):
        expected = c**j/factorial(j+1) if j > 0 and j % 2 == 0 else F(0)
        require(coeff == expected, 'sphere average')
    require(centered[3] != restored[3], 'missing variance multiplier must fail')
    print('Separate time and transverse multipliers exact, sphere series exact through degree', order)
    print('Rejected Fourier for Laplace and omitted exp(v) in the pair')


def shells():
    # Shell integral of 1/||p||_infinity in dimension k-1 over successive
    # dyadic cubes, bounded using the extrema on each shell.
    for k in (2, 3, 4):
        def lower(i):
            radius = F(1, 2**i)
            return ((2*radius)**(k-1)-radius**(k-1))/radius
        ratio = lower(1)/lower(0)
        require(all(lower(i+1) == ratio*lower(i) for i in range(20)), 'shell scaling')
        require(ratio == F(1, 2**(k-2)), 'infrared exponent')
        print('k =', k, 'exact shell ratio =', ratio)
    require(lower(1) != lower(0)/2, 'wrong dimension')


if __name__ == '__main__':
    transfer()
    faces()
    smears()
    shells()
