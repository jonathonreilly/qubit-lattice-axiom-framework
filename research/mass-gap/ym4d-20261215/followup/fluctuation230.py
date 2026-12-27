"""Finite independent algebra controls for WF230. Python 3 and NumPy."""
from itertools import product
from math import sqrt
import numpy as np


def f(b):
    return 1-sqrt(b/(4+b))


for t in (1, 2, 11, 90):
    d = np.diff(np.eye(t+2)[:, 1:-1], axis=0)
    mat = d.T@d
    freq = 2-2*np.cos(np.pi*np.arange(1, t+1)/(t+1))
    assert np.max(abs(np.linalg.eigvalsh(mat)-freq)) < 1e-12
    for b in (0, 0.5, 6, 12):
        ratio = np.trace(np.linalg.solve(mat+b*np.eye(t), mat))/t
        assert abs(ratio-np.mean(freq/(freq+b))) < 1e-12
        assert abs(ratio-f(b)) <= 2/t

for n in (3, 4, 5):
    total_rank = 0
    raw = force = 0.
    for p in product(range(n), repeat=4):
        w = np.exp(2j*np.pi*np.array(p)/n)-1
        h = np.eye(4)*np.vdot(w, w)-np.outer(w, w.conj())
        vals = np.linalg.eigvalsh(h)
        assert np.linalg.norm(h@w) < 1e-12
        rank = np.count_nonzero(vals > 1e-10)
        total_rank += 3*rank
        raw += 3*rank/2
        force += 3*vals.sum()/4
    assert total_rank == 9*(n**4-1)
    assert abs(force/n**4-18) < 1e-10
    assert abs((raw-force/12)/n**4-(3-4.5/n**4)) < 1e-10

assert 2.90 < 2+4*f(6) < 3
assert 6*f(4) < 2  # forgetting the gauge zeros loses the bound
print("WF230: sine trace, gauge counts, flat moment and adverse control passed")
