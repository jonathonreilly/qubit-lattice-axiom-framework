"""Exact upper bound for the Haar mean of the k-step row sum of the transported non-backtracking
operator B_U on G (Z^4, no wrap).

T_fg(U) = sum over k-step non-backtracking arc paths f -> g of the orthogonal transports R_path(U).
E_Haar ||T_fg||_HS^2 = sum over ordered path pairs of E Tr(R_p^T R_p') <= 4 Z_fg,
Z_fg = number of ordered pairs of paths f -> g with equal mark (centre parity), because a pair with
different marks has Haar mean zero (g -> -g on one complementary link) and |Tr| <= 4.
Hence E sum_g ||T_fg||_HS <= 2 S_k(f), S_k(f) = sum_g sqrt(Z_fg).

Marks are compared through a 128-bit XOR-linear hash: equal marks give equal hashes, so the hashed
Z is >= the true Z and the printed S is an upper bound for the true S (safe direction).
For k <= KEXACT the exact marks are used as well and the two must agree.
Prints integers and rational brackets only.  Usage: python3 -I block_rowsum.py KMAX [KEXACT]"""
import sys, os
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graph import Indexed, neighbours, link_hash

def r_bracket(beta, depth=14):
    """Rational bracket for r = I_2/I_1 from R_i = beta/(2i+2+beta R_{i+1}), 0 < R_depth < beta/(2 depth+2)."""
    lo, hi = Q(0), beta / (2 * depth + 2)
    for i in range(depth - 1, 0, -1):
        lo, hi = beta / (2 * i + 2 + beta * hi), beta / (2 * i + 2 + beta * lo)
    return lo, hi

def sqrt_up(n, scale=10**6):
    s = isqrt(n)
    if s * s == n:
        return Q(s)
    return Q(isqrt(n * scale * scale) + 1, scale)

def sqrt_dn(n, scale=10**6):
    return Q(isqrt(n * scale * scale), scale)

def rows(kmax, kexact, root=(0, 0, 0, 0, 0)):
    G = Indexed()
    r = G.id(root)
    rlo, rhi = r_bracket(Q(1))
    print("r(1) bracket:", float(rlo), float(rhi), " 1/r(1) ~", float(1 / rhi))
    exact_id = {}
    def exact_bits(a, b):
        for n, u in neighbours(G.nodes[a]):
            if G.ids.get(n) == b:
                m = 0
                for l in u:
                    m ^= 1 << exact_id.setdefault(l, len(exact_id))
                return m
        raise AssertionError
    for first, h0 in G.nb(r):
        kind = "parallel" if G.nodes[first][4] == root[4] else "adjacent"
        states = Counter({(r, first, 0): 1})          # arc f = (r -> first); mark of steps after f
        ex = Counter({(r, first, 0): 1})
        for k in range(1, kmax + 1):
            nxt = Counter()
            for (p, c, h), n in states.items():
                for nb, hh in G.nb(c):
                    if nb != p:
                        nxt[(c, nb, h ^ hh)] += n
            states = nxt
            if k <= kexact:
                nx = Counter()
                for (p, c, m), n in ex.items():
                    for nb, hh in G.nb(c):
                        if nb != p:
                            nx[(c, nb, m ^ exact_bits(c, nb))] += n
                ex = nx
            assert sum(states.values()) == 5 ** k
            N = Counter(); Z = Counter()
            for (p, c, h), n in states.items():
                N[(p, c)] += n; Z[(p, c)] += n * n
            if k <= kexact:
                Zx = Counter()
                for (p, c, m), n in ex.items():
                    Zx[(p, c)] += n * n
                assert Zx == Z, "hash and exact marks disagree"
            S_up = sum(sqrt_up(z) for z in Z.values())
            SN_dn = sum(sqrt_dn(n) for n in N.values())
            theta_up = 2 * S_up * rhi ** k
            print(f"arc {kind:8s} k={k:2d} endpoints={len(N):6d} sumN={5**k:9d} sumZ={sum(Z.values()):10d} "
                  f"sum sqrt(Z) <= {float(S_up):12.2f}  sum sqrt(N) >= {float(SN_dn):12.2f}  "
                  f"(2S)^(1/k) <= {float(2*S_up)**(1/k):.4f}  2 S r(1)^k <= {float(theta_up):.5f}"
                  f"  {'PASS' if theta_up < 1 else 'no'}{' [exact marks agree]' if k <= kexact else ''}", flush=True)

if __name__ == "__main__":
    kmax = int(sys.argv[1]); kexact = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    rows(kmax, kexact)
