"""MA61 finite diagnostics. No large Wilson integrals."""
from collections import Counter
from itertools import combinations, product
from math import ceil, cos, cosh, exp, expm1, isclose, log, pi, sin, sqrt, tanh
from scipy.integrate import quad


def geometry(side, cuts):
    def neighbor(x, i):
        return tuple(t + int(j == i) for j, t in enumerate(x))

    def layer(x):
        return max(0, max(x) - side, -min(x))

    def edgelevel(e):
        return max(layer(e[0]), layer(e[1]))

    use = Counter()
    mixed = Counter()
    for x in product(range(-cuts, side + cuts + 1), repeat=4):
        for i, j in combinations(range(4), 2):
            y, z = neighbor(x, i), neighbor(x, j)
            t = neighbor(y, j)
            edges = ((x, y), (x, z), (y, t), (z, t))
            levels = [edgelevel(e) for e in edges]
            if max(levels) > cuts or min(levels) == max(levels):
                continue
            assert max(levels) == min(levels) + 1
            assert levels.count(min(levels)) == 1
            use.update(edges)
            mixed[max(levels)] += 1
    for j in range(1, cuts + 1):
        d = side + 2 * (j - 1)
        # Eight faces. Each has three edge directions, and each
        # tangential edge on an incident face has one outward square.
        assert mixed[j] == 8 * 3 * d * (d + 1)**2
    assert max(use.values()) <= 6
    print("mixed plaquettes", [mixed[j] for j in range(1, cuts + 1)],
          "max link count", max(use.values()))


def weights(a, n):
    W, w = [0.], []
    for _ in range(n + 1):
        w.append(sqrt(1 + a * W[-1]**2))
        W.append(W[-1] + w[-1])
    return W, w


def sign_test():
    # A stationary Ising chain. Given the Gaussian at a cut, the
    # posterior mean of the left spin is tanh(sqrt(beta) Z).
    b, n, a = 0.85, 6, 0.1
    rho = tanh(b)
    W, w = weights(a, n)
    table = {}
    for pair in (-2, 0, 2):
        def integrate(func):
            return quad(lambda t: exp(-t*t/2) / sqrt(2*pi) *
                        func(t, tanh(b*pair + sqrt(b)*t)), -12., 12.,
                        epsabs=1.e-13, epsrel=1.e-13)[0]

        m = integrate(lambda t, h: h)
        second = integrate(lambda t, h: h*h)
        deriv = integrate(lambda t, h: t*h)
        assert abs(deriv - sqrt(b) * (1 - second)) < 1.e-11
        assert deriv**2 <= second - m*m + 1.e-11
        table[pair] = m, second - m*m, deriv
    q = [rho**(2*j) for j in range(n+1)]
    raw, energy, prob = 0., 0., 0.
    mid = [0.] * n
    for state in product((-1, 1), repeat=n+1):
        p = 0.5
        mark = 0.
        grad = [0.] * (n+1)
        for i, (x, y) in enumerate(zip(state, state[1:])):
            p *= (1 + rho*x*y)/2
            mean, var, d = table[x+y]
            c = w[i] * rho**i
            mark += c * mean
            grad[i] += c * sqrt(b) * d
            grad[i+1] += c * sqrt(b) * d
        for i, (x, y) in enumerate(zip(state, state[1:])):
            mean, var, _ = table[x+y]
            mid[i] += p*q[i]*(var + (mean - (x + rho*y)/2)**2)
        prob += p
        raw += p * mark**2
        # Derivatives of the ambient Gaussian convolution on R^(n+1).
        energy += p * sum(d*d for d in grad)
    assert abs(prob - 1) < 1.e-12
    loss = sum(w[i]**2 * (q[i] - q[i+1]) for i in range(n))
    lower = sum((W[i+1]**2-W[i]**2) * q[i+1] for i in range(n))
    assert max(abs(4*mid[i]-q[i]+q[i+1]) for i in range(n)) < 1.e-10
    # Path Jacobian bound 4 beta in place of Wilson's 24 beta.
    assert raw >= lower and energy <= b * loss
    assert isclose(loss - a*lower, q[0]-w[n]**2*q[n], abs_tol=1.e-11)
    print("sign sum norm2/lower %.7f %.7f, ambient energy/upper %.7f %.7f"
          % (raw, lower, energy, b*loss))



def metropolis():
    # One pinned link, all six staples equal. Its first component
    # has Haar law x=cos(theta), with density proportional to sin^2.
    b = 2.
    length = 1/sqrt(b)
    def weight(x):
        return exp(6*b*(x-1.))
    def move(t):
        x = cos(t)
        def integrand(u):
            y = cos(length)*x + sin(length)*sin(t)*u
            return (y-x)**2 * min(weight(x), weight(y))
        slope = sin(length)*sin(t)
        kink = x*(1-cos(length))/slope if slope else 2.
        pts = [kink] if abs(kink)<1 else []
        return sin(t)**2 * quad(integrand, -1, 1, points=pts,
                                epsabs=1.e-13)[0]/8
    # The common Haar constant and normalizer cancel.
    raw = quad(move, 0, pi, epsabs=1.e-12)[0]
    energy = quad(lambda t: sin(t)**4*weight(cos(t)), 0, pi,
                  epsabs=1.e-12)[0]
    assert 0 < b*raw/energy <= exp(.75)/12
    d, m = 12, 500
    steps = ceil(d*m*m/100)
    gain = 12*exp(-.75)*d*m*m*(-expm1(log(.6)/steps))
    assert gain>150
    print("pinned beta*form/energy %.7f, discrete coefficient %.5f" %
          (b*raw/energy, gain))


def limits():
    q, s = 1/64, 5
    assert 1 / cosh(s) < q
    assert 300 * log(5/3) > 6*s*s
    # A refresh channel with a 1/1000 rare state. Check every
    # positive superlevel of the nonnegative test mark.
    masses = [0.001, 0.009, 0.99]
    h = [2., 1., 0.]
    stay = exp(-2.)
    p = [[u*(stay*int(i==j) + (1-stay)*v)
          for j, v in enumerate(masses)] for i, u in enumerate(masses)]
    alpha = min(sum(p[i][j] for i in range(k) for j in range(k, 3)) /
                sum(masses[:k]) for k in (1, 2))
    moment = sum(u*y*y for u,y in zip(masses, h))
    both = sum(p[i][j]*h[i]*h[j] for i in range(3) for j in range(3))
    energy = moment - sum(u*y for u,y in zip(masses, h))**2
    assert alpha > 4/5 and alpha**2 + (both/moment)**2 <= 1.
    assert exp(-2*energy/moment) <= both/moment
    assert (1-exp(-1)) < 4/5
    print("escape %.7f, rare energy coefficient %.6f" %
          (alpha, 300 * log(5/3)))
    err = []
    for m in (400, 4000, 40000):
        _, w = weights((s/m)**2, m-1)
        err.append(abs(1/w[-1] - 1/cosh(s)))
    assert err[0] > err[1] > err[2] and err[-1] < 1.e-5
    print("sech(5) %.8f, last absolute error %.8f" % (1/cosh(s), err[-1]))
    def return_at(t):
        return sum(2.**(-k) * exp(-t/k) for k in range(1, 161))
    ratios = [return_at(t+1)/return_at(t) for t in (1, 100, 1000)]
    assert exp(-1) < ratios[0] < ratios[1] < ratios[2] < 1
    print("gapped %.7f, 160-rate truncation" % exp(-1),
          " ".join("%.7f" % v for v in ratios))


if __name__ == "__main__":
    geometry(2, 3)
    sign_test()
    metropolis()
    limits()
