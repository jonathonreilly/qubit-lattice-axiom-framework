"""Four Haar rows with an explicit two-mode transfer. Not a Wilson simulation."""
import numpy as np
from numpy.polynomial import Polynomial

from controls import channel, circles, sphere


def four_rows(n, d, charged, neutral):
    x, w = sphere(n)
    e, h = 2*x, 4*x**2 - 1
    k0 = 1 + neutral**d * np.outer(h, h)
    k = k0 + charged**d * np.outer(e, e)
    assert 4*charged + 3*neutral < 1 and k.min() > 0
    weights = np.einsum("i,j,k,l->ijkl", w, w, w, w)
    # Convert the two four-cycle weights to densities against product Haar.
    def densities(k):
        a, b = circles(k)
        return [p / np.sum(weights * p) for p in (a, b)]

    u, p = densities(k)
    flip = (np.eye(n) + np.eye(n)[::-1]) / 2
    hidden = [channel(law, flip, 0, 1, 2, 3) for law in (u, p)]
    b = np.log(k[::-1, :] / k)
    log = np.log(u/p)
    change = log[::-1] - log
    rhs = b[:, None, None, :] - b[:, :, None, None]
    assert np.max(abs(change - rhs)) < 3e-14
    # Compare an integral over two seam changes with the odd eigenvalue.
    diff = 1 - k[::-1, :] / k
    total = np.sum(weights * u * diff[:, :, None, None] * diff[:, None, None, :])
    odd = charged**(4*d)
    expected = 4*odd / (1 + odd + neutral**(4*d))
    assert abs(total / expected - 1) < 1e-9
    return x, w, weights, [(u, p), hidden, densities(k0)], total, expected


def heat_test():
    largest = 0.
    for neutral in (.02, .195**2, .058):
        x, w, weights, laws, total, expected = four_rows(12, 2, .195, neutral)
        # The heat transform on these polynomials is exact through degree four.
        basis = [Polynomial([1]), Polynomial([0, 2])]
        for i in range(2, 5):
            basis.append(basis[1] * basis[i-1] - basis[i-2])
        values = np.array([p(x) for p in basis])
        slopes = np.array([p.deriv()(x) for p in basis])
        degree = np.arange(5)
        eigen = degree * (degree + 2)
        for time in (0., .041, .17):
            coeff = values.T * np.exp(-time * eigen)
            # Density integration weights the input index. Differentiate the output.
            coeff = coeff * w[:, None]
            heat = coeff @ values
            angular = coeff @ slopes
            generator = (coeff * -eigen) @ values
            for a, b in laws:
                items = []
                for law in (a, b):
                    other = channel(law, heat, 1, 2, 3)
                    items.append([channel(other, mat, 0) for mat in (heat, angular, generator)])
                (p, dp, gp), (q, dq, gq) = items
                # One of four equal terms in minus the entropy derivative.
                entropy_drop = -np.sum(weights * (gp*np.log(p/q) - (p/q-1)*gq))
                force = np.sum(weights * p * (1-x**2)[:, None, None, None] *
                               (dp/p - dq/q)**2)
                assert min(force, entropy_drop) > 0
                largest = max(largest, abs(entropy_drop / force - 1))
        print("neutral eigenvalue, two seam integral, odd trace", neutral, total, expected)
    print("maximum relative entropy derivative error", largest)
    assert largest < 2e-8


if __name__ == "__main__":
    heat_test()
