"""SH318b. Exact finite diagnostics, using no samples from a Gibbs law."""
from fractions import Fraction as F
from math import comb


def area(xs, a, b):
    return sum((xs[t+1][0]-xs[t][0])*(xs[t+1][1]-xs[a][1])
               for t in range(a, b))


def split(xs, a, b):
    if b-a == 1:
        return (xs[b][0]-xs[a][0])*(xs[b][1]-xs[a][1])
    c = (a+b)//2
    cross = (xs[b][0]-xs[c][0])*(xs[c][1]-xs[a][1])
    return split(xs, a, c) + split(xs, c, b) + cross


def increments():
    xs = [(F(3*i+2, i*i+1), F((-1)**i*(i+3), i+1)) for i in range(20)]
    for a in range(19):
        for b in range(a+1, 20):
            assert split(xs, a, b) == area(xs, a, b)
    a, c, b = 1, 9, 18
    assert area(xs, a, b) != area(xs, a, c) + area(xs, c, b)


def heat():
    # Finite, symmetric averaging on odd and even circles.
    # Neither the algebra nor its control requires a semigroup assumption.
    for n in (7, 8, 21):
        p = [F(0)]*n
        for l in range(11):
            p[(l-5) % n] += F(comb(10, l), 2**10)
        assert sum(p) == 1 and all(p[i] == p[-i] for i in range(n))
        x = [F((3*i+1)**2, 1+i) for i in range(n)]
        h = [F(4*i-1, i*i+2) for i in range(n)]
        y = [F(2-i**3, i+1) for i in range(n)]

        def K(f):
            return [sum(p[i-j]*f[j] for j in range(n)) for i in range(n)]

        def dx(f):
            return [f[(i+1) % n]-f[i] for i in range(n)]

        def times(f, g):
            return [a*b for a, b in zip(f, g)]

        def pairing(f, g):
            return sum(times(f, g))

        term = K(times(h, dx(x)))
        main = times(h, dx(K(x)))
        comm = [a-b for a, b in zip(term, main)]
        exact = []
        for i in range(n):
            u = [p[i-j]*(h[j]-h[i]) for j in range(n)]
            exact.append(sum((u[j-1]-u[j])*x[j] for j in range(n)))
        assert exact == comm
        lhs = pairing(times(h, dx(x)), K(K(y)))
        assert lhs == pairing(main, K(y)) + pairing(exact, K(y))
        assert lhs != pairing(main, K(y))


def local_lemma():
    # Sufficient elementary local-lemma inequality with a cubic overlap budget.
    # The chosen constants test the exponent, not a bound on a specific patch.
    C = 2**10
    u = F(1, 2**22)
    degree = C/u**3
    p = (4*u)**4
    v = 1/(2*(degree+1))
    assert p <= v*(1-degree*v)
    assert (4*u)**3 > v
    assert (4*(u/2))**4 * (C/(u/2)**3) == p*degree/2


def powers():
    k = F(1, 4)
    W = k/2
    L = (1+k)/2
    assert 16*(1-L) > 8*F(1, 2)
    assert W+k+W/2 <= F(1, 2)
    # Powers of beta in the denominator before fixed logarithmic factors.
    bounds = [
        2*k,                        # terminal multiplier
        1-W-3*k/2,                  # dyadic tangent sum and test derivative
        1-2*k,                      # product errors
        F(1, 2)-k/2+W,              # derivative of S_W
        1-k/2-3*k/2,                # interior force error
        1-k/2-k,                    # interior derivative
        F(1, 2)-k/2+2*(k/4),        # two smoothed links and one derivative
    ]
    assert min(bounds) >= F(1, 2)
    assert 1-W-2*k < F(1, 2)       # absolute increments
    assert F(1, 2)-k/2+k/8 < F(1, 2)  # only one smoothed link
    print("smallest inverse power before logarithms", min(bounds))


if __name__ == "__main__":
    increments()
    heat()
    local_lemma()
    powers()
    print("finite bilinear increments, heat commutator and parameter tests exact")
