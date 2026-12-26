"""BR208. Test the union exchange and the transfer comparison separately."""
from itertools import product
import numpy as np


def components(bits):
    start = 0
    while start < len(bits):
        end = start
        while end < len(bits) and bits[end]:
            end += 1
        if end > start:
            yield set(range(start, end))
        start = end + 1


def exchange():
    n, k = 9, 3
    words = [v for v in product((0, 1), repeat=n)
             if all(len(c) < k for c in components(v))]
    legal = set(words)
    missed = crossed = 0
    for x, y in product(words, repeat=2):
        union = [a or b for a, b in zip(x, y)]
        if all(union):
            crossed += 1
            # The k consecutive faces pull both entire components with them.
            t = set()
            for v in (x, y):
                for c in components(v):
                    if c & {3, 4, 5}:
                        t |= c
            assert {3, 4, 5} <= t <= set(range(1, 8))
            for v in (x, y):
                assert tuple(0 if i in t else a for i, a in enumerate(v)) in legal
            continue
        stop = union.index(0)
        assert x[:stop]+y[stop:] in legal and y[:stop]+x[stop:] in legal
        # Exchanging just the relative differences can break the size test.
        wrong = next(i for i in range(n) if x[i] == y[i])
        missed += x[:wrong]+y[wrong:] not in legal or y[:wrong]+x[wrong:] not in legal
    assert crossed and missed
    print(f"Pairs {len(words)**2}, crossings {crossed}, failed difference swaps {missed}")


def transfer():
    # Time reversal exchanges records. The true sum is positive definite,
    # while the approximant has a negative eigenvalue.
    a, t = 0.001, 0.08
    m = np.array([[1+a, 1+t], [1-t, 1+a]])
    records = [m, m.T]
    b = sum(records)
    eps = abs(np.log((m[0, 0]*m[1, 1])/(m[0, 1]*m[1, 0])))
    left = np.stack([q.sum(axis=1)/np.sqrt(q.sum()) for q in records], axis=1)
    reflection = np.eye(2)[::-1]
    model = left @ reflection @ left.T
    assert np.max(abs(np.log(model/b))) <= eps
    w, v = np.linalg.eigh(left.T @ left)
    root = (v*np.sqrt(w)) @ v.T
    h = root @ reflection @ root
    assert np.linalg.eigvalsh(h)[0] < 0 < np.linalg.eigvalsh(b)[0]
    assert np.allclose(np.linalg.eigvalsh(model), np.linalg.eigvalsh(h), atol=1e-13)
    for j in (1, 2, 7):
        p = np.linalg.matrix_power(b/np.linalg.norm(b, 2), 2*j)
        q = np.linalg.matrix_power(h/np.linalg.norm(h, 2), 2*j)
        assert abs(np.log(np.trace(p)/np.trace(q))) <= 4*j*eps
        assert max(abs(np.linalg.eigvalsh(p)-np.linalg.eigvalsh(q))) <= np.expm1(4*j*eps)
    print("Reflected factor, negative mode, even trace and eigenvalue bounds passed")


if __name__ == "__main__":
    exchange()
    transfer()
