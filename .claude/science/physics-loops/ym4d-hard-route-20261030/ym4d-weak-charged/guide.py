"""Floating-point diagnostics. A finite grid is not a bulk certificate."""
import argparse
from itertools import product
from time import monotonic

import numpy as np
from scipy.linalg import solve
from scipy.sparse import csr_matrix
from stencil import DEN, build


def trace_product(a, b):
    return np.einsum('ij,ji->', a, b).real


class Symbols:
    def __init__(self):
        size, terms, length2 = build()
        self.size = size
        self.length = length2 / (DEN*81)
        self.eye = np.eye(size)
        parts = {}
        for (shift, i, j), coeffs in terms.items():
            parts.setdefault(shift, []).append((i, j, coeffs))
        self.shifts = np.array(list(parts))
        self.blocks = []
        for entries in parts.values():
            r, c, v = zip(*entries)
            self.blocks.append((np.array(r), np.array(c), np.array(v).T))

    def symbol(self, k):
        out = np.zeros((8, self.size, self.size), dtype=complex)
        for (r, c, v), phase, shift in zip(
                self.blocks, np.exp(1j*self.shifts @ k), self.shifts):
            t = phase*v / DEN
            for m in range(6):
                out[m, r, c] += t[m]
            out[6, r, c] += (1j*shift[0])*t[0]
            out[7, r, c] -= (shift[0]**2 / 2)*t[0]
        out[1] /= 3
        out[2] *= 1j / 9
        out[3] /= -54
        out[4:6] /= 81
        return out

    def integrand(self, k):
        s, a, d, e, c, n, s1, s2 = self.symbol(k)
        x = solve(s, self.eye, assume_a='her', check_finite=False)
        def left(m):
            return (csr_matrix(m.T) @ x.T).T
        u, v, t = left(a), left(d), left(s1)
        u2 = u @ u
        mixed = trace_product(left(s2) - t @ t, u2)
        mixed += 2*trace_product(u @ t, v)
        direct = trace_product(v, left(d.conj().T)) - 2*trace_product(left(e), u)
        charged = mixed + direct - trace_product(x, c) - 2*self.length
        neutral = -trace_product(x, n)/2 - self.length
        return np.array([charged, neutral])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('size', type=int)
    p.add_argument('--full', action='store_true')
    p.add_argument('--point', nargs=4, type=float, metavar=('K0','K1','K2','K3'))
    args = p.parse_args()
    symbols = Symbols()
    if args.point:
        print('point:', args.point, 'charged, neutral:', symbols.integrand(args.point))
        return
    m = args.size
    if m <= 0 or m % 2:
        p.error('size must be positive and even')
    nodes = (np.arange(m)+0.5)*2*np.pi/m
    if not args.full:
        nodes = nodes[:m//2]
    start = monotonic()
    total = np.zeros(2)
    count = 0
    for k in product(nodes, repeat=4):
        total += symbols.integrand(k)
        count += 1
    charged, neutral = total/count
    print(f"GUIDE midpoint N={m}, full={args.full}, {count} nodes, "
          f"charged={charged:.12f}, neutral={neutral:.12f}, "
          f"total={charged+neutral:.12f}, seconds={monotonic()-start:.2f}")


if __name__ == "__main__":
    main()
