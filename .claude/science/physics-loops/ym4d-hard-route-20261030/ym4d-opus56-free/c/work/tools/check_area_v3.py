# Check of the third version of Appendix C (one induction for all boxes (k,m;k+m+1,k+m+1)).
# Part 1: a program that knows only the box test and the Lemmas 1.2 (c), 1.3 computes upper bounds
#         for all d_i(e) (e = exponents of the sides) and compares them with the claims of Lemma C.2.
# Part 2: the induction of Proposition C.3 for all pairs (k,m), run with these derived bounds.
# Part 3: the claims used in Lemma C.5.
# Part 4: scalar inequalities as printed.
# usage: python3 -I check_area_v3.py [control]     (control: some constants are lowered; must fail)
from math import log, exp, inf
import itertools, sys

control = len(sys.argv) > 1
C_y1 = 0.0009 if control else 0.001      # y_p <= C_y1 q_p for p >= a
C_d1 = 0.0038 if control else 0.0041     # delta, m >= k
C_d2 = 0.0195 if control else 0.0201     # delta, m = k-1
ok = True; nbad = 0; worst = {}
def bad(*a):
    global ok, nbad
    ok = False; nbad += 1
    if nbad < 12: print("BAD", *a)

def lse(x, y):
    if x < y: x, y = y, x
    if y == -inf: return x
    return x + log(1 + exp(y - x)) if y - x > -700 else x

def tables(d, q, top):
    """log of the best upper bound for d_i(e), e_i <= top[i], derived from the test 50 eps = q"""
    D = {}; dirs = range(d); cells = {}
    for e in itertools.product(*[range(t + 1) for t in top]):
        cells.setdefault(sum(e), []).append(e)
    for i in dirs:
        D[(i, tuple(0 if j == i else 1 for j in dirs))] = log(q / 50)
    l10, l06, l2 = log(0.1), log(0.6), log(2)
    for s in sorted(cells):
        if s < d - 1: continue
        for e in cells[s]:                      # rule 1.2 (c)
            for i in dirs:
                if e[i] == 0: continue
                v = D.get((i, e[:i] + (e[i] - 1,) + e[i+1:]))
                if v is not None and v <= l10:
                    w = l06 + 2 * v
                    if w < D.get((i, e), inf): D[(i, e)] = w
        change = True
        while change:                           # rule 1.3 (inside one level)
            change = False
            for e in cells[s]:
                for i in dirs:
                    for j in dirs:
                        if j == i or e[j] == 0: continue
                        f = e[:j] + (e[j] - 1,) + e[j+1:]
                        v = D.get((i, f))
                        if v is None: continue
                        u = D.get((j, f[:i] + (f[i] + 1,) + f[i+1:]))
                        if u is None: continue
                        w = lse(l2 + v, u)
                        if w < D.get((i, e), inf) - 1e-13:
                            D[(i, e)] = w; change = True
    return D

cnt = 0
def le(name, D, i, e, b):
    global cnt
    cnt += 1
    v = D.get((i, e))
    if v is None: bad(name, i, e, "not derived"); return
    r = exp(v - b)
    if r > worst.get(name, 0): worst[name] = r
    if v > b + 1e-9: bad(name, i, e, exp(v), exp(b))

def lam(x):                                     # log of -log(1-2 o), x = log o
    o = exp(x) if x > -700 else 0.0
    return log(-log(1 - 2*o)) if o > 1e-12 else x + log(2)

for q in (0.5, 0.3, 0.1, 0.01, 1e-4):
    L = log(q); E = lambda p: L * 2**p          # log q_p
    for d in (4, 3):
        P = 13
        D = tables(d, q, (6, 8, P, P) if d == 4 else (6, 8, P))
        tr = lambda p, pp: (p, pp) if d == 4 else (p,)
        for k in range(1, 6):
            # x_m : side 2^k n_0 fixed, box (k; m,...,m), the d_i with e_i = m, others m+1
            for m in range(k - 1, 7):
                X = E(m) + log(0.1) - 2**(m-k+1) * log(5)
                for i in range(1, d):
                    e = [k] + [m+1] * (d-1); e[i] = m
                    le("x_m (d=%d)" % d, D, i, tuple(e), X)
                    if d == 4:                    # one or two more doublings
                        for j in range(1, d):
                            if j != i:
                                f = e[:]; f[j] = m + 2
                                le("2.006 x_m", D, i, tuple(f), log(2.006) + X) if f[1] <= 8 else None
                        f = [k] + [m+2] * (d-1); f[i] = m
                        le("4.04 x_m", D, i, tuple(f), log(4.04) + X) if f[1] <= 8 else None
            # y_p : sides 2^k n_0, 2^a n_1 fixed
            for a in range(k, 8):
                for p in range(a - 1, P):
                    Y = E(p) + (log(0.02) if p == a - 1 else log(C_y1))
                    if d == 4:
                        le("y_p", D, 2, (k, a, p, p+1), Y); le("y_p", D, 3, (k, a, p+1, p), Y)
                        if p + 2 <= P:
                            le("2.006 y_p", D, 2, (k, a, p, p+2), log(2.006) + Y)
                            le("2.006 y_p", D, 3, (k, a, p+2, p), log(2.006) + Y)
                    else:
                        le("y_p (d=3)", D, 2, (k, a, p), Y)
            # delta : d_1 in long boxes
            for m in range(max(1, k - 1), 8):
                for p in range(m + 1, P):
                    B = log(C_d1 if m >= k else C_d2) + (p-m-1) * log(4) + E(m)
                    le("delta m>=k (d=%d)" % d if m >= k else "delta m=k-1 (d=%d)" % d, D, 1, (k, m) + tr(p, p), B)
                    if m + 1 <= 6 and k <= 6 and (m, k) != (k, m):    # exchanged directions
                        if k <= 8 and m <= 6: le("delta exchanged", D, 0, (m, k) + tr(p, p), B)
        # Part 2: the induction of Proposition C.3
        O = {}
        v = D[(1, (1, 1) + tr(3, 3))]
        if v > log(0.1): bad("start")
        O[(1, 1)] = log(0.54) + v
        claim = lambda k, m: log(0.01) + 2**(k+m-1) * L
        if O[(1, 1)] > claim(1, 1): bad("C.3 start", q, d, exp(O[(1, 1)]), exp(claim(1, 1)))
        for s in range(3, 12):
            for k in range(1, 7):
                m = s - k
                if m < 1 or m > 8 or k > 6: continue
                p = k + m                          # exponent before the last transverse doubling
                if p + 1 > P: continue
                if m >= k: prev, i, e = (k, m-1), 1, (k, m-1) + tr(p, p)
                else:      prev, i, e = (k-1, m), 0, (k-1, m) + tr(p, p)
                if prev not in O or (i, e) not in D: continue
                dd = D[(i, e)]
                if dd > log(0.0804) + 1e-9: bad("C.3 exponent", q, d, k, m, exp(dd))
                g = lam(2 * O[prev] + exp(dd))
                g = lse(log(3) + g, D[(2, (k, m) + tr(p-1, p))])
                if d == 4: g = lse(log(3) + g, D[(3, (k, m, p+1, p-1))])
                O[(k, m)] = g
                cnt += 1
                r = exp(g - claim(k, m)); worst["C.3 claim"] = max(worst.get("C.3 claim", 0), r)
                if g > claim(k, m): bad("C.3 claim", q, d, k, m, r)
        # Part 3: Lemma C.5: d_i(e) with e_i = K, e_j >= K+1, s = sum (e_j-K-1): <= 2.06^s eps(2^K n)
        for K in range(0, 4):
            for e in itertools.product(range(K, 7), repeat=d):
                for i in range(d):
                    if e[i] != K or min([e[j] for j in range(d) if j != i]) <= K: continue
                    s = sum(e[j] - K - 1 for j in range(d) if j != i)
                    B = s * log(2.06) + E(K) - log(50)
                    if B <= log(0.1): le("2.06^s (d=%d)" % d, D, i, e, B)
print("claims compared with the mechanical derivation:", cnt)
for n in worst: print("   largest derived/claimed  %-22s %.4f" % (n, worst[n]))

def chk(name, a, b):
    if not a <= b + 1e-15: bad(name, a, b)
u = 0.01
chk("h1", 2 + 0.6*u, 2.006); chk("h2", 2*2.006 + 0.6*2.006**2*u, 4.04); chk("h3", 2*4.04 + 0.6*4.04**2*u, 8.2)
chk("c1", 0.6, 0.6); chk("c2", 0.6*2.006**2, 2.42); chk("c3", 0.6*4.04**2, 10); chk("c4", 0.6*8.2**2, 50)
chk("8.2u <= 1/10", 8.2*u, 0.1)
chk("-log(1-2o) <= 2.2 o, o <= 0.08", -log(1-0.16)/0.08, 2.2)
chk("0.1/5", 0.1/5, 0.02); chk("0.1/25", 0.1/25, 0.004)
chk("2.42*0.02^2", 2.42*0.02**2, 0.001); chk("2.42*0.001", 2.42*0.001**2, 0.001)
chk("2*0.6*0.02^2+0.001", 1.2*0.02**2 + 0.001, 0.0015)
chk("sum", sum(4.0**(-l - 2**l + 1) for l in range(1, 9)), 0.064)
chk("0.0015*0.064", 0.0015*0.064, 0.0001)
chk("start", 0.54*0.0041*4, 0.01); chk("start d", 0.0041*4/4, 0.1)
chk("4^k 2^(-2^k)", max(4.0**k * 2.0**(-2**k) for k in range(1, 9)), 1)
chk("4^k 2^(-2^(k-1))", max(4.0**k * 2.0**(-2**(k-1)) for k in range(2, 9)), 4)
chk("0.0201*4 <= 0.1", 0.0201*4, 0.1); chk("e^0.1", exp(0.1), 1.2)
chk("2.2*1.2e-4", 2.2*1.2e-4, 2.7e-4); chk("step", 9*2.7e-4 + 5.006*0.001, 0.01)
chk("C.5", 4*0.54*(1 + 2.006 + 4.04 + 8.2), 33); chk("C.5 thermal", 4*0.54*(1 + 2.006 + 4.04), 15.3)
chk("C.5 transverse", 4*0.54*3.006, 6.5)
chk("2.06", 2 + 0.6*0.1, 2.06)
chk("A_l", max((2.0**(c+1)*1.54 + 1.08) / 2.0**(c+3) for c in range(12)), 1)
chk("0.34", 0.34, log(2)/2); chk("Thm 3 region", 1e-3, log(2)/10/64)
print("ALL OK" if ok else "FAILED (%d)" % nbad)
