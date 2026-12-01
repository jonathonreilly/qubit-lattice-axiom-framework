"""Float stand-in for the few SymPy calls in row 1868's replay (row 2030 check).
Only the linear algebra changes; the matrix construction code is the author's, verbatim."""
import sys
sys.path.append('/Users/jonreilly/Library/Python/3.13/lib/python/site-packages')
import numpy as np


class M:
    def __init__(self, a):
        self.a = np.asarray(a, dtype=float)
    def inv(self, method=None):
        return M(np.linalg.inv(self.a))
    def __mul__(self, other):
        return M(self.a @ other.a)
    def __getitem__(self, ij):
        return self.a[ij]
    def todok(self):
        r, c = np.nonzero(self.a)
        return {(i, j): self.a[i, j] for i, j in zip(r, c)}


def MutableSparseMatrix(n, m, d):
    a = np.zeros((n, m))
    for (i, j), v in d.items():
        a[i, j] = v
    return M(a)


def Rational(p, q=1):
    return p / q
