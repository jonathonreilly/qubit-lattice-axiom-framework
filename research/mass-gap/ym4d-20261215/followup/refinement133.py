"""SM133 and RF133. Finite identities and parameter stress tests only."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, log, sqrt


def markov(initial, final):
    return Q(7 if initial == final else 1, 8)


def endpoints():
    # Binary link, counting convention for the transition.
    # Earlier inner variables disappear only after their factors cancel.
    for previous, z, y in product(range(2), repeat=3):
        def score(shell):
            return (1 + y + 3*shell - 4*z) ** 2
        haar = sum(Q(score(s), 2) for s in range(2))
        prior = sum(markov(previous, x) * markov(x, yy) * markov(z, s) * score(s)
                    for x, yy, s in product(range(2), repeat=3))
        assert prior == sum(markov(z, s) * score(s) for s in range(2))
        assert haar/4 <= prior <= 7*haar/4
        biased = sum(markov(previous, x)*x for x in range(2))
        assert biased != Q(1, 2)
    print("8 shell changes, interior summation and wrong endpoint law detected")


def parameters():
    cases = 0
    for h in (4, 20, 256, 4096, 2**30):
        for U in (2, 4, h**0.5, h, h**4, 1.e70):
            W = U*h**6+h**7
            rho = 1 + h/U
            D = 1 + log(2+h)/log(2+rho)
            assert W*D**3 / (U*h**7) < 20
            for factor in (10, 1000, 1.e12):
                K = D**3*factor
                M = K*W
                H = log(2+M/U)
                d = 1+H/log(2+rho)
                assert d <= 10*(D+log(2+K))
                assert H*sqrt(rho) <= 2*d*rho
                assert log(2+M) <= log(U) + H + 1.e-11
                b = U*h**4*d**2
                for ratio in (0, .5, 1., sqrt(rho), rho+1, 1.e9):
                    tau = ratio*b
                    degree = ceil(100*(b+tau)/log(2+ratio))
                    # log bound on remainder for unit exponent constant
                    rem = b+(degree+1)*(1+log(b)-log(degree+1))
                    assert rem < -4*b-tau-log(16)
                    assert degree*H <= 250*(H*b*sqrt(rho)+d*tau)
                    cases += 1
    print("parameter and Taylor cases", cases)


if __name__ == "__main__":
    assert __debug__
    endpoints()
    parameters()
