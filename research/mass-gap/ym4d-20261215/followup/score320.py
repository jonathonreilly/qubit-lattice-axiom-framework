"""AS320. Exact algebra plus deterministic angular quadrature, no trajectories."""
from fractions import Fraction as Q
from math import cos, sin, exp, log, pi, fsum


def harmonic():
    # Compare coefficients independently of the hit probability.
    H = [Q(0)]
    for j in range(1, 121):
        H.append(H[-1]+Q(1, j))
        log_square = sum(Q(1, k*(j-k)) for k in range(1, j))
        assert H[j]-H[j-1] == Q(1, j)
        assert H[j]**2-H[j-1]**2 == log_square+Q(1, j*j)
    # Exact reference-cost cancellation, even at a very rare prescribed point.
    rare = Q(1, 10**40)
    f = [2*rare, 2*(1-rare)]  # densities against probability counting Haar
    M = Q(2)
    assert sum(v/2*M/v for v in f) == M
    assert M/f[0] == 10**40
    # Reusing the hidden exterior changes mean log hit.
    p1, p2 = Q(1, 4), Q(3, 4)
    assert p1*p2 < ((p1+p2)/2)**2
    # For a bounded likelihood error, the coin and reference biases multiply.
    fnew = [Q(5, 4)*f[0], 2-Q(5, 4)*f[0]]
    coin = [Q(4, 5)*f[0]/M, f[1]/M]
    assert all(Q(4, 5) <= u/v <= Q(5, 4) for u, v in zip(fnew, f))
    assert sum(v/2/p for v, p in zip(fnew, coin)) <= M*Q(5, 4)**2


def angular():
    # True single-link staple size a = 6*beta when all neighbours are identity.
    # Also test a two-exterior mixture. Equal lengths give the same Haar divisor.
    a = 5.
    def quadrature(func, t0, t1, n=4096):
        return (t1-t0)/n*fsum(func(t0+(i+.5)*(t1-t0)/n) for i in range(n))
    norm = quadrature(lambda t: 2/pi*sin(t)**2*exp(a*cos(t)),0,pi)
    assert exp(a)/norm < (3*pi**3/8)*exp(.5)*(1+a)**1.5
    for weight in [1., .23]:
        def parts(t):
            return weight*exp(a*cos(t)), (1-weight)*exp(-a*cos(t))
        def score(t):
            p, n = parts(t)
            return -a*sin(t)*(p-n)/(p+n)
        def wrong(t):
            return -a*sin(t)*(2*weight-1)
        def logf(t):
            return log(sum(parts(t))/norm)
        for t0, t1 in [(0., pi), (.23, 1.15), (2., .03), (1., 1.)]:
            target = logf(t1)-logf(t0)
            assert abs(quadrature(score,t0,t1)-target) < 5e-7
            if t1 == pi and weight != 1.:
                assert abs(quadrature(wrong,t0,t1)-target) > 1


def prefix():
    # Opposite-row law of a positive, normalized two-level transfer.
    p = [[Q(17, 30), Q(2, 30)], [Q(2, 30), Q(9, 30)]]
    assert sum(map(sum,p)) == 1 and p[0][0]*p[1][1] > p[1][0]**2
    for v in range(2):
        m = sum(p[v])
        h, h2 = m, p[v][v]/m
        assert h*h2/m**2 == p[v][v]/m**2 > 1
        assert h*h/m**2 == 1  # the false substitution


if __name__ == "__main__":
    harmonic()
    angular()
    prefix()
    print("AS320 stopping series, rare targets, conditional staple rotation and pair split passed")

