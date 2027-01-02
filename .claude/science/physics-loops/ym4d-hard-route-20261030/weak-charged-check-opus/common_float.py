"""Float Bloch matrices from the row-1880 stencil (guide only, not a proof)."""
import sys
import numpy as np

def load(codedir):
    sys.path.insert(0, codedir)
    from stencil import DEN, build
    n, st, length2 = build()
    keys = list(st)
    shifts = np.array([t for (t, i, j) in keys], dtype=float)
    rows = np.array([i for (t, i, j) in keys])
    cols = np.array([j for (t, i, j) in keys])
    vals = np.array([st[k] for k in keys], dtype=float).T  # 6 x nnz
    return dict(n=n, DEN=DEN, shifts=shifts, rows=rows, cols=cols, vals=vals,
                length=length2/(DEN*81))

def mats(S, k, slots=("S", "A", "D", "E", "C", "N")):
    """Bloch matrices at (possibly complex) coarse momentum k."""
    k = np.asarray(k, dtype=complex)
    ph = np.exp(1j*(S["shifts"] @ k))
    idx = {"S": 0, "A": 1, "D": 2, "E": 3, "C": 4, "N": 5}
    fac = {"S": 1, "A": 1/3, "D": 1j/9, "E": -1/54, "C": 1/81, "N": 1/81}
    out = {}
    for s in slots:
        m = np.zeros((S["n"], S["n"]), dtype=complex)
        np.add.at(m, (S["rows"], S["cols"]), S["vals"][idx[s]]*ph)
        out[s] = m*fac[s]/S["DEN"]
    return out
