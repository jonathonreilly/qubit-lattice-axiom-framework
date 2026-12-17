"""Finite controls for TR42. No simulation of Wilson theory."""
from itertools import product
from math import comb, exp, log, sqrt
import numpy as np


def kl(p, q):
    return float(np.sum(p * np.log(p / q)))


def transfer():
    # An isotropic 4 x 4 Ising torus. The field breaks spin-flip symmetry.
    spins = np.array(list(product((-1., 1.), repeat=4)))
    side = .28 * (spins * np.roll(spins, 1, axis=1)).sum(1) + .135 * spins.sum(1)
    T = np.exp(.28 * spins @ spins.T + .5 * (side[:, None] + side[None, :]))
    vals, vec = np.linalg.eigh(T)
    assert vals[0] > 0
    R = T / vals[-1]
    root = abs(vec[:, -1])
    pi = root**2
    chain = R * root[None, :] / root[:, None]
    assert np.allclose(chain.sum(1), 1)
    r2 = R @ R
    r4 = r2 @ r2
    z2, z4 = np.trace(r2), np.trace(r4)
    P = pi[:, None] * chain
    Q = R * (R @ r2) / z4
    assert 0 < kl(P, Q) <= log(z4)
    assert np.sum(P**2 / Q) <= z4
    k2 = r2 / np.outer(root, root)
    d = np.sqrt(np.diag(k2))
    assert np.max(k2 - np.outer(d, d)) < 1e-11
    # Using just the mean diagonal as a pointwise bound fails.
    assert k2.max() > z2 + .01
    S = np.array([spins[:, 0] == v for v in (-1, 1)], float)
    U = np.array([spins[:, 2] == v for v in (-1, 1)], float)
    q = S @ np.diag(np.diag(r4) / z4) @ U.T
    rotated = S @ (r2**2 / z4) @ S.T
    assert np.allclose(q, rotated)
    tilted = S @ np.diag(r2) / z2
    assert np.all(q <= np.outer(tilted, tilted) * z2**2 / z4)
    ordinary = S @ pi
    assert abs(ordinary[0] - tilted[0]) > 1e-4
    p = S @ np.diag(pi) @ U.T
    tc = kl(p, np.outer(ordinary, ordinary))
    assert 0 < tc <= 2 * log(z2)
    assert abs(kl(p, np.outer(tilted, tilted)) - tc - 2 * kl(ordinary, tilted)) < 1e-12
    print(f"slab KL {kl(P, Q):.7f}, rotated correlation {tc:.7f}, max k2/trace {k2.max()/z2:.5f}")

    # A directed mark on consecutive slices. Compare unreflected path moments
    # with the actual squared norm. Dropping the reversed endpoint will fail.
    F = (spins[None, :, 0] - pi @ spins[:, 0]) / 2
    F = np.broadcast_to(F, chain.shape)
    g = (chain * F).sum(1)
    rev = (chain * F.T).sum(1)
    J = 9
    A = np.zeros_like(chain)
    for j in range(1, J):
        A += 2*(J-j)/J**2 * np.linalg.matrix_power(chain, 2*j-1)
    actual = np.sum(P*F**2) / J + (pi * rev) @ A @ g
    # Here F reads only the second slice, so direct gaps are even.
    direct = sum((pi * rev) @ np.linalg.matrix_power(chain, 2*abs(i-j)) @ rev
                 for i in range(J) for j in range(J)) / J**2
    wrong = np.sum(P*F**2) / J + (pi*g) @ A @ g
    assert abs(actual - direct) < 1e-12 and abs(wrong - direct) > 1e-5
    v = A @ g
    assert ((pi*(rev-g)) @ v)**2 <= 2*(pi*v) @ (v-chain@v) + 1e-12
    print(f"average square {actual:.7f}, wrong reversal {wrong:.7f}")


def private():
    # Binary entropy Taylor bound, with a control against dropping curvature.
    for i, j in product(range(-12, 13), repeat=2):
        x, y = i/48, (i-j)/48
        p = np.array([1+x, 1-x])/2
        q = np.array([1+y, 1-y])/2
        assert kl(p, q) <= (x-y)**2/(2*.75) + 1e-13
    assert kl(p, q) > (x-y)**2/2
    rho = .25
    errors = []
    for k in (4, 32, 160):
        # Integrate the posterior exactly over the binomial count.
        prob = (1+rho)/2
        err = 0.
        for j in range(k+1):
            a = comb(k, j) * prob**j * (1-prob)**(k-j)
            b = comb(k, j) * (1-prob)**j * prob**(k-j)
            posterior = (a-b)/(a+b)
            err += .5*(a*(1-posterior)**2 + b*(-1-posterior)**2)
        assert 0 < err <= 1/(k*rho**2)
        errors.append(err)
    assert errors[0] > .5 and errors[2] < .01
    print("static bit prediction MSE", *(f"{v:.6f}" for v in errors))


def tail():
    def ratio(masses, wait):
        def ret(t):
            return sum(w * exp(-e*t) for w, e in masses)
        return ret(wait+1)/ret(wait)
    L = 10**6
    massive = [(1., 1.)]
    gapless = [(2.**(-j), 1/j) for j in range(1, 201)]
    hidden = massive + [(L**-8, 1/L)]
    assert abs(ratio(massive, 300) - exp(-1)) < 1e-14
    assert ratio(gapless, 300) > .95 > ratio(gapless, 0)
    assert ratio(hidden, 0) < .4 and ratio(hidden, 16*log(L)) > .999
    print("unit increment", *(f"{v:.6f}" for v in
          (ratio(massive, 300), ratio(gapless, 300), ratio(hidden, 16*log(L)))))


if __name__ == "__main__":
    transfer()
    private()
    tail()
