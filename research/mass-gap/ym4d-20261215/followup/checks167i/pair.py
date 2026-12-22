"""Finite checks of FP and TF. Neither the high-degree estimate nor a gap follows."""
from fractions import Fraction as F
from math import comb
from itertools import product
import numpy as np


def character_test():
    # Direct moments of one coordinate of the round three-sphere.
    def moment(n):
        if n % 2:
            return F(0)
        j = n // 2
        return F(comb(n, j), (j+1)*4**j)

    # Explicit polynomials, independent of applying the Haar recurrence.
    for l in [2, 3, 4, 12, 24]:
        coefficients = [(l-2*j, (-1)**j * comb(l-j, j) * 2**(l-2*j))
                        for j in range(l//2+1)]

        def average(k):
            return sum(c*moment(m+k) for m, c in coefficients)

        assert all(average(k) == 0 for k in range(l))
        assert average(l) == F(1, 2**l)
        assert average(l+1) == 0 and average(l+2) > 0
    print("Character orthogonality and first surviving moments passed")


def hermite_test():
    # Independent four-dimensional product Gauss-Hermite cubature for each mark.
    t, a = np.polynomial.hermite_e.hermegauss(14)
    p = np.array(list(product(range(len(t)), repeat=4)))
    x = t[p]
    weights = a[p].prod(axis=1)/(2*np.pi)**2
    beta = 1.125
    u = np.array([.5, -.5, .5, .5])
    v = np.array([.5, -.5, -.5, .5])

    def integrate(w):
        masses = weights*np.exp(np.sqrt(beta)*(x @ w) - beta)
        return (masses.sum(), masses @ x/np.sqrt(beta),
                (x.T @ (masses[:, None]*x)-np.eye(4)*masses.sum())/beta)

    m, r, h = integrate(u)
    n, s, k = integrate(v)
    # Test 1 - w.v + 4(w.v)^2 with all trace subtractions.
    computed = m*n - r@s + 4*np.sum(h*k)
    predicted = np.exp(-beta)*(1-u@v+4*(u@v)**2)
    assert abs(computed-predicted) < 2e-12
    assert abs(computed - predicted*np.exp(beta)) > .1
    print("Hermite two-mark residual %.3g" % abs(computed-predicted))


def loss_test():
    # A finite rotation model for the accumulation step only. Global hidden sign
    # couples two pairs. The latent array is not a product after integration.
    grid = np.array(list(product(range(3), repeat=4)))
    i, j, k, l = grid.T
    scores = np.array([0., 1., -1.])
    fields = .7*scores[i]+.2*scores[j]-.9*scores[k]-.4*scores[l]
    interaction = .8*((i == j).astype(float)+(k == l))
    prior = np.exp(interaction)*np.cosh(fields)
    kernel = 1 + 2*np.eye(3)
    display = np.kron(np.kron(kernel, kernel), np.kron(kernel, kernel)) @ prior
    assert np.linalg.matrix_rank(display.reshape(9, 9)) > 1
    display /= np.linalg.norm(display)
    ratios = []
    for matrix in [display.reshape(9, 9), display.reshape(9, 9).T]:
        ratios.extend(matrix.sum(axis=0)**2/(9*(matrix**2).sum(axis=0)))
        # Include the section left after projecting the other pair first.
        col = matrix.mean(axis=1)
        ratios.append(col.sum()**2/(9*(col @ col)))
    delta = 1 - max(ratios)
    assert 0 < delta < 1
    one = np.exp(np.eye(3)).ravel()
    one /= one.sum()
    alpha = 9*one.min()
    law = np.kron(one, one)
    idx = ((grid[None, :, :]-grid[:, None, :]) % 3) @ np.array([27, 9, 3, 1])
    block = np.sqrt(law[:, None])*display[idx]
    purity = np.linalg.norm(block.T @ block)**2
    mean = law @ display[idx]
    bound = (1-alpha*delta)**2
    assert np.linalg.norm(block, 2)**4 <= purity <= mean @ mean <= bound < 1
    # With no direct interaction and no fields, every rotation fixes the display.
    trivial = np.sqrt(law[:, None])*np.ones((81, 81))/9
    assert abs(np.linalg.norm(trivial, 2)-1) < 2e-12
    print("Correlated pairs, purity %.9g mean %.9g upper %.9g" %
          (purity, mean @ mean, bound))


if __name__ == "__main__":
    assert __debug__
    character_test()
    hermite_test()
    loss_test()
