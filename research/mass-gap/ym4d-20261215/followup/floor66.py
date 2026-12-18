"""Fourth plaquette differences and linear face energy of the four shifts."""
from itertools import product
import numpy as np

rng = np.random.default_rng(6622)


def unit_product(edges):
    # Use the deficit formula to keep small fourth differences visible.
    a, b = np.ones(len(edges)), np.zeros((len(edges), 3))
    for j in range(4):
        x = edges[:, j]
        r = np.linalg.norm(x, axis=1)
        c, v = np.cos(r), x * np.sinc(r[:, None] / np.pi)
        a, b = a*c - (b*v).sum(axis=1), a[:, None]*v + c[:, None]*b + np.cross(b, v)
    return -.5 * ((a-1)**2 + (b*b).sum(axis=1))


def column(n, same=False):
    h = np.sqrt(n) * np.sin(np.pi * np.arange(1, n+1)/(n+1))
    beta = n**3
    e = np.eye(3)[[0, 0 if same else 1, 0, 0 if same else 1]]
    total = 0.
    for mask in product((0, 1), repeat=4):
        v = np.asarray(mask)[:, None] * e
        dx = np.roll(v, -1, axis=0) - v
        links = dx * (h[:, None, None] / np.sqrt(beta))
        total += (-1)**sum(mask) * beta * unit_product(links).sum()
    scale = (h**4).sum() / beta
    if same:
        assert abs(total) < 1e-9
    else:
        assert abs(total/scale + 2) < 50/n**2
        print(f"layers={n}  normalized fourth difference {total/scale:.6f}")


def energy(n):
    # Horizontal edges act periodically on a small 2-torus, with vertical
    # padding, one occupied time and nonconstant rotations around time.
    L, T = 6, 5
    b = np.zeros((T, L, L, n+2, 3))
    h = np.sqrt(n) * np.sin(np.pi * np.arange(1, n+1)/(n+1))
    for x, y in product((2, 3), repeat=2):
        b[2, x, y, 1:-1, (x+y) % 2] = h
    R = np.array([np.linalg.qr(rng.normal(size=(3, 3)))[0] for _ in range(T)])

    def step(v):
        return np.einsum("tij,txyzj->txyzi", R, np.roll(v, -1, axis=0))

    def diff(v, j):
        return np.roll(v, -1, axis=j) - v

    x = [None, diff(b, 1), diff(b, 2), np.zeros_like(b)]
    v = step(b) - b
    power = 0.
    wrong = 0.
    for j in (1, 2, 3):
        face = x[j] - step(x[j]) + diff(v, j)
        wrong += ((x[j] - step(x[j]) - diff(v, j))**2).sum()
        power += (face**2).sum()
        for k in range(1, j):
            power += ((diff(x[k], j) - diff(x[j], k))**2).sum()
    vertical = (diff(b, 3)**2).sum()
    assert abs(power - 6*vertical) < 1e-9 and power <= 12*np.pi**2
    assert wrong > n**2
    print(f"layers={n}  shift energy {power:.6f}  reversed temporal sign rejected")


if __name__ == "__main__":
    for length in (16, 64, 256):
        column(length)
        column(length, True)
        energy(length)
