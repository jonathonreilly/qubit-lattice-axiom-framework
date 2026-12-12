"""Own arc-state DP (explicit nonbacktracking successor loop, not the vertex recurrence) for the
three folded vertex-return tables O, M, C of row 2178. Labels use the lane's key() formula
(any labels are allowed; same labels needed to compare numbers)."""
import os, sys
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[v]="1"
import numpy as np
from g2 import step, L
def key(i, bits):
    lim = (1 << 64) - 1
    x = (i + 23) * 0x94d049bb133111eb & lim
    x = (x ^ (x >> 27)) * 0xbf58476d1ce4e5b9 & lim
    return (x ^ (x >> 31)) % (1 << bits)
def run(q, phases, bits, last, dtype):
    M = 1 << bits
    def tag(a, c):
        t = 0
        for (l, tv) in step[a]['comp']:
            t ^= key(32 * ((c + L(tv)) % phases) + l, bits) if bits else 0
        return t
    zero = (lambda: np.zeros((192, q, M), dtype=object)) if dtype is object else (lambda: np.zeros((192, q, M), dtype=dtype))
    cur = zero(); out = [1, 0]
    for kk in range(6):
        a = kk; s = step[a]
        cur[s['rev'], L(s['t']) % q, tag(a, 0)] += 1
    for n in range(2, last + 1):
        new = zero()
        tot = [sum(cur[6*v+k] for k in range(6)) for v in range(32)]
        for a in range(192):
            v = a // 6; s = step[a]
            Sv = tot[v] - cur[a]
            if bits:
                T = np.empty_like(Sv)
                for par in range(phases):
                    tg = tag(a, par); idx = np.arange(M) ^ tg
                    T[par::phases] = Sv[par::phases][:, idx]
                Sv = T
            new[s['rev']] = np.roll(Sv, L(s['t']) % q, axis=0)
        cur = new
        out.append(sum(cur[k][0, 0] for k in range(6)))
    return out
if __name__ == "__main__":
    which = sys.argv[1]
    if which == "O":
        r = run(1024, 1, 0, 56, object)
    elif which == "C":
        r = run(128, 1, 4, 46, object)
    elif which == "Mu":
        r = [int(x) for x in run(256, 2, 8, 46, np.uint64)]
    elif which == "Mf":
        r = [float(x) for x in run(256, 2, 8, 46, np.float64)]
    print(which, r)
