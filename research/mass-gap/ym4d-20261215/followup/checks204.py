"""Finite checks for round 204. These do not verify the Wilson estimates."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt

import numpy as np


def open_path():
    # Reconstruct the retained paths by state sums, without a matrix product.
    t = np.array([[5., 1., 2.], [1., 4., 1.], [2., 1., 6.]])
    u = np.array([1., 2., 3.])
    u /= np.linalg.norm(u)
    for j in range(4):
        rows = []
        for length in (2*j, 2*j+1):
            p = np.zeros((3,) * (j+1))
            for x in product(range(3), repeat=length+1):
                w = u[x[0]] * u[x[-1]]
                for a, b in zip(x, x[1:]):
                    w *= t[a, b]
                p[x[:j+1]] += w
            rows.append(p / p.sum())
        p, q = rows
        x = np.linalg.matrix_power(t, j) @ u
        x /= np.linalg.norm(x)
        ratio = x @ t @ x / np.linalg.norm(t @ x)
        assert abs(ratio - 1/sqrt(np.sum(q*q/p))) < 2e-14
        assert ratio < np.sum(np.sqrt(p*q)) < 1
    print("FC: four retained-path lengths, both affinity comparisons")


def roots():
    # A two-level test with small overlap and a separate commuting control.
    n = 12
    v = np.array([1e-7, sqrt(1-1e-14)])
    p = np.outer(v, v)
    s = np.diag([1., 2e-12])
    w = np.exp(1j*pi/n)
    for _ in range(4):
        a = p+w*s
        w -= np.trace(np.linalg.matrix_power(a, n)) / (
            n*np.trace(np.linalg.matrix_power(a, n-1) @ s))
    assert abs(np.trace(np.linalg.matrix_power(p+w*s, n))) < 1e-12
    assert abs(np.trace(np.linalg.matrix_power(p+w*s, 2*n))) > 1.9
    assert all(abs(w/(sigma+w)) < 1 for sigma in (0.01, 1., 1e5))
    for t in (0.32, 0.999):
        # With exact top, sigma=1, roots of 1+(zt)^k are outside.
        for k in (n, 2*n, 3*n):
            z = np.exp(1j*pi/k)/t
            assert abs(np.trace(np.linalg.matrix_power(np.diag([1, z*t]), k))) < 1e-12
            assert abs(z) > 1
    print("SZ: uncancelled zero, three relative scales, exact-top controls")


def mul(a, b, k):
    # Ordinary truncated univariate polynomials with matrix coefficients.
    return [sum(a[i] @ b[j-i] for i in range(j+1)) for j in range(k+1)]


def log_coeff(a, k):
    # From Z'=(log Z)' Z.
    z = [np.trace(c) for c in a]
    assert z[0] == 1
    c = [F(0)]
    for i in range(1, k+1):
        c.append(z[i] - sum(F(p, i)*c[p]*z[i-p] for p in range(1, i)))
    return c[-1]


def replica_tests():
    # Unequal positive open laws. First and second channel play 4 and 6.
    raw = [np.array(a, dtype=object) for a in (
        [[2, 4, 1], [1, 3, 1], [6, 1, 7]],
        [[7, 1, 2], [2, 5, 1], [3, 1, 1]],
        [[1, 1, 4], [5, 2, 2], [3, 2, 1]])]
    laws = [a * F(1, a.sum()) for a in raw]
    x = np.array([[1, 2], [-2, 0], [3, -1]], dtype=object)
    kernels = [np.outer(f, f) for f in x.T]
    one = np.ones((3, 3), dtype=object)
    zero = one * 0
    count = 0
    for k in range(1, 4):
        for choices in product(range(2), repeat=k):
            target = F(1)
            for i, a in enumerate(laws[:k]):
                left, right = x[:, choices[i-1]], x[:, choices[i]]
                target *= left @ a @ right - (left @ a).sum()*(a @ right).sum()
            observed = F(0)
            # Polarization extracts the multilinear term directly in the
            # physical state basis. Vary also the weights next to each cut.
            for marks in product((0, 1), repeat=k):
                block = [np.eye(3, dtype=object)] + [zero]*k
                for i, a in enumerate(laws[:k]):
                    kernel = [one, kernels[choices[i]] * marks[i]] + [zero]*(k-1)
                    tilt = np.diag([1, -2, 4]).astype(object) * marks[i]
                    row = [a, a @ tilt] + [zero]*(k-1)
                    block = mul(mul(block, row, k), kernel, k)
                square = mul(block, block, k)
                cube = mul(square, block, k)
                observed += (-1)**(k-sum(marks)) * (
                    log_coeff(block, k) + log_coeff(cube, k) - 2*log_coeff(square, k))
            assert observed == target and target != 0
            count += 1
    print("HM/GM:", count, "exact unequal-slab polarization identities")


def degree_eight():
    for mean in (0, 2):
        for var in (1, 4):
            samples = np.array([mean-int(sqrt(var)), mean+int(sqrt(var))], dtype=object)
            a = np.ones((2, 2), dtype=object)*F(1, 2)
            z = [a, a*np.outer(samples, samples), a*0]
            square = mul(z, z, 2)
            answer = log_coeff(z, 2) + log_coeff(mul(square, z, 2), 2) - 2*log_coeff(square, 2)
            assert answer == -2*var*mean**2 - F(5, 2)*var**2
    print("GM: exact quadratic correction, zero and nonzero means")


def gaussian():
    # Directional derivative at rank one against a full-rank perturbation.
    g, w = np.polynomial.hermite.hermgauss(30)
    g = g*sqrt(2)
    w = w/sqrt(pi)
    x = np.array([[1., 0.], [0.2, -0.5], [-1.2, 0.5]])
    q0 = np.array([[0.13, 0.], [0., 0.]])
    direction = np.array([[-0.06, 0.], [0., 0.06]])

    def evaluate(t):
        root = np.sqrt(np.diag(q0+t*direction))
        value = score = ibp = 0.
        for i, j in product(range(len(g)), repeat=2):
            h = root * np.array([g[i], g[j]])
            a = np.exp(x @ h)
            p = a/a.sum()
            center = x - p @ x
            cov = center.T @ (p[:, None]*center)
            mass = w[i]*w[j]
            value += mass*np.log(a.sum())
            score += mass*np.trace(direction @ cov)/2
            ibp += mass*(h @ (p @ x) - np.trace((q0+t*direction) @ cov))
        assert abs(ibp) < 1e-10
        return value, score

    base, score = evaluate(0.)
    h = 1e-4
    diff = (4*evaluate(h)[0] - evaluate(2*h)[0] - 3*base)/(2*h)
    assert abs(diff-score) < 2e-9
    print("GM: singular endpoint Gaussian derivative and integration by parts")


def isolated():
    # Compute the coefficient of the normalized joint covariance directly
    # by differentiating four raw moments on each 3 by 3 table.
    x = np.array([-1.1, 0.4, 1.2])
    y = np.array([-0.3, -1., 0.6])
    a = np.array([0.3, -0.7, 1.])
    b = np.array([1., -0.5, 0.5])
    nodes, mass = np.polynomial.hermite.hermgauss(40)
    nodes *= sqrt(2)
    mass /= sqrt(pi)
    noise = 0.37
    answer = np.zeros(3)
    predicted = 0.
    for i, j in product(range(len(nodes)), repeat=2):
        u, v = noise * nodes[i], noise * nodes[j]
        left = np.array([2., 1., 2.]) * np.exp(u*x)
        right = np.array([3., 1., 1.]) * np.exp(v*y)
        left /= left.sum()
        right /= right.sum()
        law = np.outer(left, right)
        local = np.outer(x**2, y**2)
        mult = mass[i]*mass[j]
        predicted += mult * (left @ (a*x**2) - left @ a * (left @ x**2)) * (
            right @ (b*y**2) - right @ b * (right @ y**2))
        for idx, scale in enumerate((0., 0.25, 0.5)):
            first = (np.outer(x, y)
                     - (right @ y + scale*v/noise**2)*x[:, None]
                     - (left @ x + scale*u/noise**2)*y[None, :])
            density = [law, law*first, law*(0.5*first**2+local)]
            z1, z2 = density[1].sum(), density[2].sum()

            def averaged(test):
                c0, c1, c2 = [np.sum(t*test) for t in density]
                return np.array([c0, c1-z1*c0, c2-z1*c1+(z1*z1-z2)*c0])

            answer[idx] += mult * (averaged(np.outer(a, b))[2] -
                                   averaged(a[:, None]) @ averaged(b[None, :])[::-1])
    assert abs(answer[1]-predicted) < 2e-10
    assert abs(answer[0]-predicted) > 1e-5
    assert abs(answer[2]-predicted) > 1e-5
    print("IE: normalized covariance, two quarters and two incorrect weights")


if __name__ == "__main__":
    open_path()
    roots()
    replica_tests()
    degree_eight()
    gaussian()
    isolated()
