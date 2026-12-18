"""Direct finite row entropies, twisted oscillator precision and radial quadrature."""
import numpy as np


def rows():
    T = np.array([[2., .1, .03], [.1, 2.02, .09], [.03, .09, 1.93]])
    T /= np.linalg.eigvalsh(T)[-1]
    d = 9
    period = 4 * d
    powers = [np.linalg.matrix_power(T, k) for k in range(period + 1)]

    def entropy(*times):
        grid = np.indices((3,) * len(times))
        prob = 1.
        for i, t in enumerate(times):
            prob = prob * powers[(t - times[i-1]) % period][grid[i-1], grid[i]]
        prob /= np.trace(powers[period])
        assert abs(prob.sum() - 1) < 1e-13
        return -(prob * np.log(prob)).sum()

    def info(l, r, s):
        return (entropy(0, l, s) + entropy(0, r, s)
                - entropy(0, s) - entropy(0, l, r, s))

    q = {j: entropy(0, 1) + entropy(0, j) - entropy(0, 1, j)
         + (np.diag(powers[period]) / np.trace(powers[period])
            @ np.log(np.diag(powers[period]) / np.trace(powers[period])))
         for j in range(2, period)}
    assert np.max(np.diff(list(q.values()))) < 0
    for l in range(1, d):
        bounds = []
        for r, s in ((d + l - 1, 2 * d), (d, 2 * d + l - 1)):
            exact = info(l, r, s)
            assert abs(exact - sum(q[r-i] - q[s-i] for i in range(l))) < 1e-12
            bounds.append(exact / l)
        assert bounds[0] - 1e-13 <= q[d] - q[2*d] <= bounds[1] + 1e-13
    print("16 exact row comparisons and 8 one-step bounds")


def twist():
    rng = np.random.default_rng(6620)
    l, r, s, u = 4, 7, 15, 18
    for w in (.01, .2, .9):
        Id = np.eye(3 * u)
        Q = 2 * np.cosh(w) * Id
        for t in range(u):
            a = slice(3 * t, 3 * t + 3)
            j = 3 * ((t + 1) % u)
            b = slice(j, j + 3)
            Q[a, b] = -np.linalg.qr(rng.normal(size=(3, 3)))[0]
            Q[b, a] = Q[a, b].T
        C = np.linalg.inv(Q)

        def residual(*pins):
            P = Id.reshape(u, 3, -1)[list(pins)].reshape(-1, 3 * u)
            E = Id[3*l:3*l+3]
            return E - E @ C @ P.T @ np.linalg.solve(P @ C @ P.T, P)

        def var(k):
            return np.sinh(l*w) * np.sinh((k-l)*w) / (np.sinh(w) * np.sinh(k*w))

        A = residual(0, r, s) / np.sqrt(var(r))
        B = residual(0, s) / np.sqrt(var(s))
        assert np.linalg.norm(A @ C @ B.T - np.eye(3) * np.sqrt(var(r)/var(s))) < 1e-10
        L = np.linalg.cholesky(C)
        eig = np.linalg.eigvalsh(L.T @ (B.T @ B - A.T @ A) @ L)
        assert np.max(abs(eig[3:-3])) < 1e-10
        peak = np.sqrt(1 - var(r)/var(s))
        assert np.max(abs(np.r_[eig[:3] + peak, eig[-3:] - peak])) < 1e-10
    print("3 noncommuting oscillator tests including residual eigenvalues")


def coefficient():
    x = (np.arange(20000) + .5) * .002
    for h, a, b in ((.12, .5, 1.12), (.12, .62, 1), (.05, .7, 1.25)):
        def logv(c):
            return np.log(-np.expm1(-2 * c * x))

        actual = .002 * np.sum(x*x * (logv(b-h)+logv(a)-logv(b)-logv(a-h))) / (2*np.pi**2)
        goal = np.pi**2/720 * ((a-h)**-3-a**-3-(b-h)**-3+b**-3)
        assert abs(actual - goal) < 2e-10
    direct = .002 * np.sum(x**3 / np.sinh(x)) / (2*np.pi**2)
    assert abs(direct - np.pi**2/16) < 1e-11
    print(f"3 four-row integrals and one-step coefficient {direct:.9f}")


if __name__ == "__main__":
    rows()
    twist()
    coefficient()
