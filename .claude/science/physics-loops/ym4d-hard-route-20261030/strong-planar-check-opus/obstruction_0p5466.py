"""Checker's recount of the 0.5466 path-floor obstruction (row 1889, end of section 7).

Enumerates simple paths on the child wheel row (normals Z x Z/4, rungs P_t, P_0 pinned) and on the
pinned root cylinder, and recomputes the final recursion in exact rationals."""
from fractions import Fraction as F
from collections import Counter


def nbN(t, i):
    return [("N", t - 1, i % 4), ("N", t + 1, i % 4), ("N", t, (i - 1) % 4), ("N", t, (i + 1) % 4)]


def child_nb(v):
    if v[0] == "N":
        _, t, i = v
        out = nbN(t, i)
        if t != 0:
            out.append(("P", t))
        return out
    _, t = v
    out = [("N", t, i) for i in range(4)]
    for s in (t - 1, t + 1):
        if s != 0:
            out.append(("P", s))
    return out


def root_nb(v):
    _, t, i = v
    return [w for w in nbN(t, i) if (w[1], w[2]) != (0, 0)]


def enum(start, nbf, Lmax):
    """Counts by length n (edges) of simple paths from start: by terminal type and terminal site."""
    byend = [Counter() for _ in range(Lmax + 1)]
    stack = [(start, (start,))]
    while stack:
        v, path = stack.pop()
        n = len(path) - 1
        byend[n][v] += 1
        if n < Lmax:
            for w in nbf(v):
                if w not in path:
                    stack.append((w, path + (w,)))
    return byend


LM = 6
src = ("N", 0, 0)
# normal-only paths
norm_only = enum(src, lambda v: nbN(v[1], v[2]), LM)
no_tot = [sum(c.values()) for c in norm_only]
no_off0 = [sum(k for v, k in c.items() if v[1] != 0) for c in norm_only]
no_max = [max([k for v, k in c.items() if v != src] or [0]) for c in norm_only]
print("normal-only simple path counts n=0..6:", no_tot)
print("  ending off section 0:", no_off0)
print("  max at one nonzero displacement:", no_max)
print("  total minus max:", [a - b for a, b in zip(no_tot, no_max)])

ch = enum(src, child_nb, LM)
ch_norm = [sum(k for v, k in c.items() if v[0] == "N") for c in ch]
ch_rung = [sum(k for v, k in c.items() if v[0] == "P") for c in ch]
ch_max = [max([k for v, k in c.items() if v[0] == "N" and v != src] or [0]) for c in ch]
print("child-graph simple paths with normal terminal n=0..6:", ch_norm)
print("child-graph simple paths with rung terminal n=0..6:", ch_rung)
print("child normal total minus max nonzero displacement:", [a - b for a, b in zip(ch_norm, ch_max)])

# root: min over free sites in a window
mins = None
for t in range(-6, 7):
    for i in range(4):
        if (t, i) == (0, 0):
            continue
        r = enum(("N", t, i), root_nb, 6)
        cnt = [sum(c.values()) for c in r]
        mins = cnt if mins is None else [min(a, b) for a, b in zip(mins, cnt)]
print("root pinned min simple counts n=0..6 over |t|<=6:", mins)

claims = {
    "L0 (1,4,12,36,98,254,582)": ([1, 4, 12, 36, 98, 254, 582], no_tot),
    "prefix off 0 (2,10,30,86) n=1..4": ([0, 2, 10, 30, 86], no_off0[:5]),
    "U1 (1,3,9,24,62,116,76)": ([1, 3, 9, 24, 62, 116, 76], mins),
    "L* normal-only minus max (1,3,10,26,86,206,62)": ([1, 3, 10, 26, 86, 206, 62],
                                                     [a - b for a, b in zip(no_tot, no_max)]),
}
# L1 = L0 + 6x^4 + 54x^5 + 30x^6 (exponent = spins = edges+1): edges 3,4,5
claims["L1 normal terminal (child graph)"] = ([1, 4, 12, 42, 152, 284, 582], ch_norm)
# B1 = 2x^3+12x^4+42x^5+128x^6+322x^7 : edges 2..6
claims["B1 rung terminal (child graph)"] = ([0, 0, 2, 12, 42, 128, 322], ch_rung)
K1 = [1, 3, 10, 26 + 5, 86 + 30, 206 + 15, 390]
claims["K1 child normal minus max displacement"] = (K1, [a - b for a, b in zip(ch_norm, ch_max)])
for name, (claim, actual) in claims.items():
    ok = all(c <= a for c, a in zip(claim, actual))
    print(("OK  " if ok else "BAD ") + name, "claim", claim, "actual", actual)

# exact recursion at x = 2733/20000 using the note's coefficients
x = F(2733, 20000)
L0 = x + 4*x**2 + 12*x**3 + 36*x**4 + 98*x**5 + 254*x**6 + 582*x**7
B0 = 2*x**3 + 12*x**4 + 42*x**5 + 128*x**6
B1 = B0 + (194 + 128) * x**7
L1v = L0 + 6*x**4 + 54*x**5 + 30*x**6
Lstar = x + 3*x**2 + 10*x**3 + 26*x**4 + 86*x**5 + 206*x**6 + 390*x**7
K1v = Lstar + 5*x**4 + 30*x**5 + 15*x**6
U1 = x + 3*x**2 + 9*x**3 + 24*x**4 + 62*x**5 + 116*x**6 + 76*x**7
H, B = L1v, B1
def down(q):  # round down to 1e-12: the map is monotone, so rounded iterates stay lower bounds
    return F((q.numerator * 10**12) // q.denominator, 10**12)


L1v, B1, L0, K1v, U1 = map(down, (L1v, B1, L0, K1v, U1))
H, B = L1v, B1
for _ in range(40):
    V = H * (H + 4 * B)
    H, B = down(L1v * (1 + V)), down(B1 + 2 * x**3 * V)
V = H * (H + 4 * B)
M = K1v + F(7, 2) * B1 + (L0 - x + 6 * x**3) * V
need = 1 - 2 * U1 * M
Zinf = U1 / need
q = (2 * Zinf * (1 + H) + 8 * Zinf * B) / (1 - H)
print("x=2733/20000: L0,L1,B1,K1 =", [round(float(v), 6) for v in (L0, L1v, B1, K1v)],
      "H,B ->", round(float(H), 6), round(float(B), 6), "V", round(float(V), 6), "M", round(float(M), 6),
      "U1", round(float(U1), 6), "Z", round(float(Zinf), 6), "q", float(q))
print("obstruction q > 1:", q > 1)
