"""Finite algebra tests for RC44, with deliberate perturbations. No Wilson data."""
import itertools
import numpy as np


def differential(k, z):
    """Exterior product with z in ordered subset bases of C^4."""
    src = list(itertools.combinations(range(4), k))
    tgt = list(itertools.combinations(range(4), k + 1))
    d = np.zeros((len(tgt), len(src)), complex)
    for i, cell in enumerate(tgt):
        for j, axis in enumerate(cell):
            d[i, src.index(cell[:j] + cell[j + 1:])] = (-1)**j*z[axis]
    return d


def ward():
    count = 0
    for freq in itertools.product(range(4), repeat=4):
        z = np.exp(2j*np.pi*np.array(freq)/4) - 1
        d, e = differential(1, z), differential(2, z)
        a, b = d@d.conj().T, e.conj().T@e
        delta = sum(abs(z)**2)
        assert np.linalg.norm(e@d) < 1.e-12
        assert np.linalg.norm(a+b - delta*np.eye(6)) < 1.e-12
        if delta:
            p = a/delta
            assert np.linalg.norm(p@p-p) < 1.e-12
            assert np.linalg.norm(e@p)+np.linalg.norm(p@d-d) < 1.e-12
            assert np.linalg.norm((np.eye(6)-p)@d-d) > 1.
            count += 1
        else:
            defect = np.array([1., 0., 0., 0., 0., 0.])
            assert np.linalg.norm(e@defect)+np.linalg.norm(d.conj().T@defect) == 0.
            for r in (2, 8, 32):
                assert abs(np.ones((r, r)).sum()) > r
    print('Nonzero Hodge symbols and swapped-projection rejections', count)
    print('Constant flux passes both local equations and fails linear square growth')


def rare():
    # Euclidean coordinates after conjugation by square root stationary weights.
    v = np.sqrt([.25, .75])
    w = np.sqrt([1-1.e-12, 1.e-12])
    fast = np.outer(v, v)
    slow = np.eye(2)
    transfer = np.kron(fast, slow)
    vacuum = np.kron(v, w)
    rarestate = np.kron(v, [0., 1.])
    local = np.kron(np.diag([1., -1.]), slow)
    hidden = np.kron(slow, np.diag([0., 1.]))
    for mark, observed in ((local, True), (hidden, False)):
        centered = mark - np.eye(4)*(vacuum@mark@vacuum)
        result = np.linalg.norm(transfer@centered@transfer, ord=2)
        assert result < 1.e-13 if observed else result > .99
    assert np.linalg.norm(transfer@rarestate-rarestate) < 1.e-13
    assert 0. < vacuum@rarestate < 2.e-6
    print('Local compression misses the rare static state, hidden mark detects it')


if __name__ == '__main__':
    ward()
    rare()
