"""Check FD187i by explicit four-leg contractions, with negative controls."""
from itertools import product

import numpy as np


def apply(tensor, test, axis):
    out = np.tensordot(test, tensor, axes=((1,), (axis,)))
    return np.moveaxis(out, 0, axis)


def check_fold():
    rng = np.random.default_rng(187)
    n = 4
    errors = []
    wrong = []
    for _ in range(20):
        h, other = [rng.random((n*n, 7)) for _ in range(2)]
        e, f = [u @ u.T for u in rng.normal(size=(2, n, 3))]
        k = h @ other.T
        d = np.kron(e, f)
        i = np.vdot(k, d @ k)
        dup = (h @ h.T).reshape((n,)*4)
        factor = np.linalg.norm(other @ other.T)**2
        direct = np.linalg.norm(h.T @ d @ h)**2
        a = apply(apply(dup, e, 0), f, 3)
        b = apply(apply(dup, f, 1), e, 2)
        # Glue the other two legs first to form a cylinder between 0 and 3.
        cylinder = np.einsum("abcd,AbcD->aAdD", dup, dup)
        end = np.einsum("aAdD,aA,dD->", cylinder, e@e, f@f)
        errors.extend([abs(np.vdot(a, b)/direct-1), abs(np.vdot(a, a)/end-1)])
        wrong.append(abs(np.linalg.norm(apply(apply(dup, e, 0), f, 1))**2/end-1))
        assert i**2 <= factor*direct*(1+1e-13)
        assert direct <= np.linalg.norm(a)*np.linalg.norm(b)*(1+1e-13)
    print("largest relative residual", max(errors), "minimum wrong fold", min(wrong))
    assert max(errors) < 1e-12 and min(wrong) > 1e-6


def corners():
    p = np.array([.8, .2])
    full = np.zeros((4,)*4)
    for i, j, k, l in product(range(2), repeat=4):
        full[2*l+i, 2*i+j, 2*j+k, 2*k+l] = np.sqrt(p[i]*p[j]*p[k]*p[l])
    s = p @ p
    q = np.diag([1., 0.])
    r = np.diag(p)/np.sqrt(s)
    a = np.kron(r, q)
    b = np.kron(q, r)
    pair = np.kron(r, r)
    adjacent = np.vdot(apply(full, a, 0), apply(full, b, 1))
    opposite = np.vdot(apply(full, pair, 0), apply(full, pair, 2))
    print("adjacent", adjacent, "opposite maximum", opposite)
    assert abs(adjacent-s*p[0]) < 1e-12 and abs(opposite-s*s) < 1e-12
    assert adjacent > opposite


if __name__ == "__main__":
    check_fold()
    corners()
