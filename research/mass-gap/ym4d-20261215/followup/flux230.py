"""Exact algebraic checks of FL230, independent of heat-bath estimates."""
from fractions import Fraction as Fr
from math import factorial
import sympy as s


def direct(z, t, wrong=False):
    # Quaternion matrix for a circle angle X is diag(exp(iX),exp(-iX)).
    # b = exp(iF/4), a = exp(-lambda/4), formal Laurent variables.
    a, b = s.symbols("a b", nonzero=True)
    ident = s.eye(2)
    mid = [(1, 0), (2, 1), (1, 2), (0, 1)]  # twice the edge centers
    amplitudes = [z, t, z, t]
    plus = [0, 2, -2, 0]  # raw angles of positive links in units F/4
    psi = s.symbols("p:4")
    bar = s.symbols("q:4")
    edges = []
    for j, (c, k) in enumerate(zip(amplitudes, plus)):
        U = s.diag(b**k, b**(-k))
        phase = b**(-k if wrong else k)
        X = s.Matrix([[0, c*psi[j]*phase], [-s.conjugate(c)*bar[j]/phase, 0]])
        derivatives = [ident, X, X*X]
        if j < 2:
            edges.append([M*U for M in derivatives])
        else:
            edges.append([(-1)**n*U.inv()*M for n, M in enumerate(derivatives)])

    def term(j,k):
        product = ident
        for l, matrices in enumerate(edges):
            product = product * matrices[int(l == j) + int(l == k)]
        return -s.trace(product)/2

    raw = s.expand(sum(term(j,k) for j in range(4) for k in range(4)))
    total = 0
    for j, (x,y) in enumerate(mid):
        for k, (u,v) in enumerate(mid):
            cov = a**(((x-u)**2+(y-v)**2)//2)*b**(x*v-y*u)
            total += raw.coeff(psi[j]).coeff(bar[k])*cov
    predicted = (b**4 + b**-4 - 2*a**2)*(abs(z)**2+abs(t)**2)
    predicted -= 8*a*(b**3-b**-3)/(2*s.I)*s.im(z*s.conjugate(t))
    return s.expand(total-predicted)


def bracket(x, fn):
    # alternating series at these rational arguments, through degree 18
    x = Fr(x)
    series = [(-x)**k/Fr(factorial(k)) for k in range(20)]
    if fn == "cos":
        series = [(-1)**(k//2)*series[k] for k in range(0,20,2)]
        rem = x**20/factorial(20)
    elif fn == "sin":
        series = [-(-1)**(k//2)*series[k] for k in range(1,19,2)]
        rem = x**19/factorial(19)
    else:
        rem = abs(series.pop())
    return sum(series)-rem, sum(series)+rem


def signs():
    upper_pi = Fr(314160,100000)
    lower_pi = Fr(314159,100000)
    x, y = Fr(5,2), Fr(59,20)
    for u, minimum in ((x,57),(y,45)):
        assert 2*(1-bracket(u,"cos")[1])/u**2 > Fr(minimum,100)
    assert 4/upper_pi**2 > Fr(405,1000)
    assert Fr(9,32)*upper_pi*bracket(lower_pi/4,"exp")[1] < Fr(405,1000)
    assert Fr(9,32)*upper_pi*bracket(Fr(15,16),"exp")[1] < Fr(347,1000)
    for u, bound in ((x,84),(y,79)):
        w = 3*u/4
        assert 1-w**2/20+w**4/840 < Fr(bound,100)
    tail = 6*(1-bracket(Fr(15,8),"exp")[0])
    sine_scale = 4*bracket(Fr(15,16),"exp")[0]
    assert tail-2*(1-bracket(x,"cos")[1])-sine_scale*bracket(3*x/4,"sin")[0] < -Fr(1,100)
    assert tail-4-sine_scale*Fr(707,1000) < -Fr(1,100)


if __name__ == "__main__":
    signs()
    for z,t in ((1,0),(0,1),(1,1),(1,s.I)):
        assert direct(z,t) == 0
    assert direct(1,s.I,wrong=True) != 0
    print("Raw plaquette products agree. Reversed midpoint phase rejected. Rational sign bounds hold.")
