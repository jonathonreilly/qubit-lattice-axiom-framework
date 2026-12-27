"""Finite diagnostics for AX223. Run with Python 3 and NumPy, assertions on."""
from itertools import product
from math import cos, factorial, pi, prod, sin, sqrt
import numpy as np


def quat(q, p):
    a, u = q[0], q[1:]
    b, v = p[0], p[1:]
    return np.r_[a*b - u @ v, a*v + b*u + np.cross(u, v)]


def inv(q):
    return np.r_[q[0], -q[1:]]


def exponential(v, t):
    return np.r_[cos(t), sin(t)*v]


def cycle(g, v, t):
    return np.array([quat(quat(inv(left), exponential(v, t)), right)
                     for left, right in zip(g, g[1:])])


def cycles():
    m, n = np.eye(3)[:2]
    for L in (4, 8, 9):
        alpha = pi/L
        j = np.arange(1, L)
        a = np.sin(j*alpha)*np.cos(j*alpha)
        b = np.sin(j*alpha)**2
        symmetric = [b**p for p in range(1, L//2 + 1)]
        odd = [a*b**p for p in range((L-1)//2)]
        assert np.linalg.matrix_rank(np.array(symmetric+odd)) == L-1
        assert np.linalg.matrix_rank(np.array(symmetric)) < L-1

        g = [exponential((m+n)/sqrt(2), sin(pi*i/L)) for i in range(L+1)]
        g[-1] = g[0]
        changes = [quat(exponential(m, -i*alpha), exponential(n, i*alpha))
                   for i in range(L+1)]
        wrong = [quat(exponential(n, i*alpha), exponential(m, -i*alpha))
                 for i in range(L+1)]
        def changed(c):
            return cycle([quat(q, p) for q, p in zip(c, g)], m, alpha)
        target = cycle(g, n, alpha)
        assert np.max(np.abs(changed(changes) - target)) < 2e-14
        assert np.max(np.abs(changed(wrong) - target)) > 0.1
        # Differentiate exp(-j alpha m) exp(j alpha n) at n=m toward n=e_2.
        step = 1e-5
        for i in j:
            def shift(s):
                return quat(exponential(m, -i*alpha),
                            exponential(cos(s)*m + sin(s)*n, i*alpha))
            der = (shift(step)-shift(-step))/(2*step)
            expected = np.r_[0., a[i-1]*n - b[i-1]*np.cross(m, n)]
            assert np.max(np.abs(der - expected)) < 1e-9


def harmonics():
    # Exact factorial test for every tuple above the degree threshold.
    for n in (1, 2, 4):
        for degrees in product(range(8), repeat=4):
            excess = sum(degrees) - 4*n
            if excess <= 0:
                continue
            assert prod(factorial(l+1) for l in degrees) >= (
                factorial(n+1)**4 * (n+2)**excess)
        assert factorial(n+2) < factorial(n+1)*(n+3)

    # Independent radial quadrature against the analytic exponential series.
    # Midpoints integrate the endpoint-regular numerator without a quotient.
    theta = (np.arange(2048)+0.5)*pi/2048
    for beta in (0.5, 2., 5.):
        for tilt in (beta, 6*beta):
            w = np.exp(tilt*(np.cos(theta)-1.))*np.sin(theta)
            vals = []
            for l in range(7):
                integral = 2*np.mean(w*np.sin((l+1)*theta))/(l+1)
                term = (tilt/2)**l/factorial(l+1)
                series = term
                for s in range(1, 100):
                    term *= (tilt/2)**2/(s*(l+1+s))
                    series += term
                assert abs(integral-series*np.exp(-tilt)) < 1e-13
                vals.append(integral)
                assert integral/vals[0] <= (4*beta/(4*beta+1))**l + 1e-12

    def log_weight(x, y):
        # One shared plaquette, three other spatial faces per varied edge.
        return x*y + 3*x + 3*y
    assert sum(x*y*log_weight(x, y) for x, y in product((-1, 1), repeat=2)) == 4


def reversible_example():
    # Independent cross-check by symmetric diagonalization and conditioning.
    x, y = np.array(list(product((1., -1.), repeat=2))).T
    edge = np.array([[2., 1.], [1., 2.]])
    K = np.kron(edge, edge)
    k, h, eps = 2, 3, 0.4
    for coupled in (False, True):
        W = np.where(x == y, 4., 1.) if coupled else np.ones(4)
        M = np.sqrt(W)
        T = M[:, None]*K*M[None, :]
        eigenvalues, vecs = np.linalg.eigh(T)
        omega = np.abs(vecs[:, -1])
        stationary = omega**2
        P = T*omega[None, :]/(eigenvalues[-1]*omega[:, None])
        assert np.max(np.abs(P.sum(axis=1)-1.)) < 1e-13
        a = (15+sqrt(481))/8 if coupled else 1.
        D = np.where(x == y, a, 1.)
        assert np.max(np.abs(W*(K@D)-(4*a+5)*D)) < 1e-12
        assert np.max(np.abs(P-K*D[None, :]/(K@D)[:, None])) < 1e-13

        lp, lm = 3*a/(5*a+4), 3/(4*a+5)
        F = ((lm/lp)**k*(x+y)+(x-y))/2
        assert abs(np.max(np.abs(F))-1) < 1e-14
        early = np.linalg.matrix_power(P, k)@F
        late = np.linalg.matrix_power(P, k+h)@F
        assert np.max(np.abs(early - lm**k*x)) < 1e-13
        mix = lm**k*(lp**h-lm**h)/2
        assert abs(late@y/4 - mix) < 1e-13

        def score(G):
            total = 0.
            for prior, start_prob in zip(P, stationary):
                for sign in (-1, 1):
                    mask = x == sign
                    p = prior[mask]
                    prefix = p.sum()
                    p = p/prefix
                    values = G[mask]
                    m = p @ values
                    plus = p*(1+eps*values)
                    plus /= plus.sum()
                    posterior = (plus-p)/(plus+p)
                    value = 0.5*((plus+p) @ posterior**2)
                    formula = eps**2/4 * (p @ (
                        (values-m)**2/((1+eps*m)*(1+eps*(m+values)/2))))
                    assert abs(value-formula) < 1e-15
                    total += start_prob*prefix*value
            return total
        assert score(early) < 1e-25
        if coupled:
            assert mix > 0.001 and score(late) > 1e-9
            assert score(early+1e-4*y) < 0.02*score(late)
        else:
            assert abs(mix) < 1e-14 and score(late) < 1e-25


if __name__ == "__main__":
    cycles()
    harmonics()
    reversible_example()
    print("AX223 finite controls passed")
