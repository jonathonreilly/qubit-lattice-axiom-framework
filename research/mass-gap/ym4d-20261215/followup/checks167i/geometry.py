"""Finite controls, not SU(2). Use counting measure and oriented Z/3 edges."""
from itertools import product
import numpy as np


def agree(x, y):
    assert np.allclose(x, y, rtol=2e-12, atol=1e-14), (np.max(np.abs(x-y)), np.max(np.abs(y)))


def distinct(x, y):
    assert not np.allclose(x, y, rtol=1e-5, atol=1e-12)


def cells():
    # A face is g(path 1).g(path 2), with two paths in the same orientation.
    g = np.eye(3)*2 + 1
    h = np.array([2., 1., 1.])
    a = np.empty((3,)*4)
    d = np.zeros_like(a)
    for i, j, k, l in product(range(3), repeat=4):
        a[i, j, k, l] = h[i]*h[j]*h[k]*h[l]*(g[(i+j)%3] @ g[(l+k)%3])
        # Independently sum the four links from the diamond vertices to its center.
        xs = [(i-j)%3, (j-k)%3, (l-k)%3, (i-l)%3]
        d += (h[i]*h[j]*h[k]*h[l])**2 * np.einsum('a,b,c,d->abcd', *g[xs])
    return a, d


def rectangle(cell, width, height):
    row = cell
    for _ in range(1, width):
        r = row.shape[0]*3
        row = np.einsum('abcd,ABCb->aABcCd', row, cell).reshape(r, 3, r, 3)
    big = row
    for _ in range(1, height):
        s = big.shape[1]*3
        big = np.einsum('abcd,cBCD->abBCdD', big, row).reshape(row.shape[0], s, row.shape[0], s)
    return big


def cap(k):
    return np.einsum('abca->bc', k)


def q(k):
    return np.trace(cap(k))


def transfer(cell, width):
    return np.einsum('abcb->ac', rectangle(cell, width, 1))


def displacement(cell):
    # v=1, w=2. Left and top of the southeast piece stay free.
    se = rectangle(cell, 2, 1)
    pair = np.einsum('abcd,abef->dfce', se, se).reshape(9, 81)
    small, large = cap(cell), cap(rectangle(cell, 2, 2))
    # The NE cap turns 180 degrees. Its old right leg is the left inner list.
    rev = [((-j)%3)*3+(-i)%3 for i, j in product(range(3), repeat=2)]
    end = large[np.ix_(rev, rev)]
    assembled = small.ravel() @ pair @ end.ravel()
    direct = q(rectangle(cell, 3, 3))
    agree(assembled, direct)
    large_rect = rectangle(cell, 4, 2)
    fourth = np.linalg.norm(pair @ pair.T)**2
    agree(fourth, np.linalg.norm(large_rect)**2)
    distinct(fourth, np.linalg.norm(pair)**4)
    bound = np.linalg.norm(small)*np.linalg.norm(large)*fourth**.25
    assert 0 < direct < bound
    return direct/bound


def projection(cell):
    m, length = 2, 4
    square = rectangle(cell, m, m)
    strip = rectangle(cell, length, m)
    rng = np.random.default_rng(167)
    u = np.linalg.qr(rng.normal(size=(9, 3)))[0]
    v = np.linalg.qr(rng.normal(size=(9, 4)))[0]

    def compressed(k, x, y):
        return np.einsum('abcd,bi,dj->aicj', k, x, y, optimize=True).reshape(
            k.shape[0]*x.shape[1], k.shape[2]*y.shape[1])

    sigma = np.linalg.svd(compressed(square, u, v), compute_uv=False)
    tr_bound = np.linalg.norm(cap(square))*(3*4)**.25
    assert sigma.sum() <= tr_bound
    assert sigma @ sigma <= tr_bound**(2/3)*np.sum(sigma**4)**(1/3)

    # Close the two short ends with signed kernels in another direction.
    rev = [((-j)%3)*3+(-i)%3 for i, j in product(range(3), repeat=2)]
    t = transfer(cell, 2*m)
    tl = np.linalg.matrix_power(t, length)
    target = np.linalg.norm(compressed(strip, u, v))**2
    pu = u @ u.T
    pv = v @ v.T
    agree(target, pu[:, rev].ravel() @ tl @ pv[:, rev].ravel())
    distinct(target, pu.ravel() @ tl @ pv.ravel())
    reduced = np.linalg.norm(compressed(square, u, u))*np.linalg.norm(compressed(square, v, v))
    assert target <= reduced*np.linalg.eigvalsh(t)[-1]**(length-m)

    # Use arbitrary full end matrices and split their singular values.
    def split(w):
        p, s, vt = np.linalg.svd(w)
        return p*np.sqrt(s), vt.T*np.sqrt(s)

    w, z = rng.normal(size=(2, 9, 9))
    x, y = split(w)
    l, r = split(z)
    via_squares = np.vdot(compressed(square, x, l), compressed(square, y, r))
    agree(via_squares, w[:, rev].ravel() @ (t @ t) @ z[:, rev].ravel())
    return sigma.sum()/tr_bound


def main():
    assert __debug__
    a, d = cells()
    agree(np.linalg.norm(cap(a))**2, q(d))
    agree(np.linalg.norm(cap(d))**2, q(rectangle(a, 2, 2)))
    distinct(np.linalg.norm(cap(d))**2, q(a)**2)
    print("Two turns", q(d), q(rectangle(a, 2, 2)))
    for label, cell in [('A', a), ('D', d)]:
        print(label, "displaced ratio %.9g trace ratio %.9g" % (displacement(cell), projection(cell)))
    # Period bases (n,n),(-2,2) and (n,n),(0,4) for n=1,2.
    for n in [1, 2]:
        diagonal = np.trace(np.linalg.matrix_power(transfer(d, n), 2))
        ordinary = np.linalg.matrix_power(transfer(a, 4), n)
        shift = np.transpose(np.arange(81).reshape((3,)*4), np.roll(np.arange(4), n)).ravel()
        agree(diagonal, np.trace(ordinary[:, shift]))
        assert 0 < diagonal < np.trace(ordinary)
        print("Shift", n, "ratio %.9g" % (diagonal/np.trace(ordinary)))


if __name__ == "__main__":
    main()
