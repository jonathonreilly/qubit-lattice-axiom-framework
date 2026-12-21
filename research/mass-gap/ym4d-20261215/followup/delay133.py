"""DL133. Exact exponents and deterministic spectral controls, Python 3."""
from fractions import Fraction as F
from math import asinh, ceil, exp, log, log1p, pi, sin


def exponents():
    for s, p, count, margin in ((F(1, 11), F(1, 32), 6, F(299, 352)),
                                (F(1, 10), F(1, 256), 5, F(101, 1280))):
        exponent = s
        for j in range(count):
            exponent = min(4, 2*exponent-p)
            assert exponent == 2**(j+1)*s - (2**(j+1)-1)*p
        assert exponent == 3 + margin, (exponent, margin)
    assert (64*F(1, 11)-3)/63 == F(31, 693)
    # Recover the weighted quotient formula without a spectral ansatz.
    vals = [F(3+j, 8+7*j) for j in range(7)]
    answer = vals[0]**64
    for j in range(6):
        answer *= (vals[j+1]/vals[j]**2)**(2**(5-j))
    assert answer == vals[6]
    print("exponents, clipping and weighted identity passed")


def ladders():
    # The massive comparison below uses three test shells only. The proof
    # controls the full list analytically by the square of the first power sum.
    for k in (30, 60, 120):
        m = 2**k
        delay = 4*ceil(8*m*log(m)/4)
        ns = [m]
        for _ in range(6):
            ns.append(2*ns[-1]+delay)
        M = ns[-1]
        V = (2*M)**3
        assert M == 64*m+63*delay
        assert 2*V*exp(-delay/m) < m**(1/32)
        energy = [1/m, 1.1/m, 1.6/m]
        for n in ns[:-1]:
            # Factor out the smallest exponential to avoid underflow.
            def scaled(t):
                return sum(exp(-t*(e-energy[0])) for e in energy)
            assert scaled(2*n+delay) <= scaled(n)**2
        massless = 2*M*asinh(sin(pi/(2*M)))
        assert abs(massless-pi) < 1e-12
        assert -log1p(-exp(-massless)) > .04
        slow = log1p(exp(-M/m/(log(m)**2)))
        assert slow > .5*exp(-M/m/(log(m)**2))
    print("massive delay, first massless level and hidden level passed")


if __name__ == "__main__":
    assert __debug__
    exponents()
    ladders()
