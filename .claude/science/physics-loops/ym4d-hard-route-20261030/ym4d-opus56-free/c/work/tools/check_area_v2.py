# Check of the second version of Appendix C (Theorem 6 with sigma = log(1/q)/(2 n_mu n_nu)).
# Part 1: a program that knows only the box test and the Lemmas 1.2 (c), 1.3 computes upper bounds
#         for all d_i(e) and compares them with Lemma C.2 and with the numbers in C.7.
# Part 2: the recursions of C.3 and C.7 run with these bounds.
# Part 3: scalar inequalities.
# usage: python3 -I check_area_v2.py
from math import log, exp, inf
import itertools

ok = True
def bad(*a):
    global ok
    ok = False
    print("BAD", *a)

def lse(x, y):
    if x < y: x, y = y, x
    if y == -inf: return x
    return x + log(1 + exp(y - x)) if y - x > -700 else x

def tables(d, q, top):
    """log of the best upper bound for d_i(e), e_i <= top[i], from the test 50 eps = q"""
    D = {}
    dirs = range(d)
    cells = {}
    for e in itertools.product(*[range(t + 1) for t in top]):
        cells.setdefault(sum(e), []).append(e)
    for i in dirs:
        e = tuple(0 if j == i else 1 for j in dirs)
        D[(i, e)] = log(q / 50)
    l10 = log(0.1); l06 = log(0.6); l2 = log(2)
    for s in sorted(cells):
        if s < d - 1: continue
        for e in cells[s]:                      # rule 1.2 (c)
            for i in dirs:
                if e[i] == 0: continue
                f = e[:i] + (e[i] - 1,) + e[i+1:]
                v = D.get((i, f))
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
                        h = f[:i] + (f[i] + 1,) + f[i+1:]
                        u = D.get((j, h))
                        if u is None: continue
                        w = lse(l2 + v, u)
                        if w < D.get((i, e), inf) - 1e-13:
                            D[(i, e)] = w; change = True
    return D

def le(name, D, i, e, bound_log):
    v = D.get((i, e))
    if v is None: bad(name, i, e, "not derived"); return
    if v > bound_log + 1e-9: bad(name, i, e, exp(v), exp(bound_log))

cnt = 0
for q in (0.5, 0.3, 0.1, 0.01, 1e-4):
    L = log(q)
    E = lambda p: L * 2**p                       # log e_p
    # ---------------- d = 4
    top = (6, 8, 13, 13)
    D = tables(4, q, top)
    for k in range(1, 5):
        eta = lambda p: (log(0.081) if p == k - 1 else log(0.0162) if p == k else log(0.00065)) + E(p)
        for a in (k, k+1):
            for b in (k, k+1):
                for p in range(k - 1, 11):
                    le("C.2a", D, 2, (a, b, p, p+1), eta(p)); le("C.2a", D, 3, (a, b, p+1, p), eta(p))
                    le("C.2a'", D, 2, (a, b, p, p+2), log(2.03) + eta(p)); le("C.2a'", D, 3, (a, b, p+2, p), log(2.03) + eta(p))
                    le("C.2a''", D, 2, (a, b, p+1, p+1), log(0.6) + 2*eta(p)); le("C.2a''", D, 3, (a, b, p+1, p+1), log(0.6) + 2*eta(p))
                    cnt += 6
        for b in (k, k+1):
            for p in range(k, 12):
                B = log(0.0041) + (p-k)*log(4) + E(k)
                le("C.2b", D, 0, (k, b, p, p), B); le("C.2b", D, 1, (b, k, p, p), B); cnt += 2
    # C.7: side 2^k n_0 fixed
    for k in range(1, 4):
        for m in range(k - 1, 7):
            x = log(0.1) + E(m) - 2**(m-k+1)*log(5)
            for i in (1, 2, 3):
                e = [k, m+1, m+1, m+1]; e[i] = m
                le("C.7 x", D, i, tuple(e), x); cnt += 1
        for a in range(k, 8):
            for p in range(a - 1, 12):
                U = (log(0.02) if p == a-1 else log(0.001)) + E(p)
                le("C.7 U", D, 2, (k, a, p, p+1), U); le("C.7 U", D, 3, (k, a, p+1, p), U)
                if p + 2 <= 13:
                    le("C.7 U'", D, 2, (k, a, p, p+2), log(2.03)+U); le("C.7 U'", D, 3, (k, a, p+2, p), log(2.03)+U)
                cnt += 4
        for m in range(k, 7):
            for p in range(m + 1, 12):
                le("C.7 delta", D, 1, (k, m, p, p), log(0.0041) + (p-m-1)*log(4) + E(m)); cnt += 1
    # ---------------- d = 3
    top3 = (6, 8, 13)
    D3 = tables(3, q, top3)
    for k in range(1, 5):
        eta = lambda p: (log(0.081) if p == k - 1 else log(0.0162) if p == k else log(0.00065)) + E(p)
        for a in (k, k+1):
            for b in (k, k+1):
                for p in range(k - 1, 12):
                    le("C.2a d3", D3, 2, (a, b, p), eta(p)); cnt += 1
        for b in (k, k+1):
            for p in range(k, 12):
                B = log(0.0041) + (p-k)*log(4) + E(k)
                le("C.2b d3", D3, 0, (k, b, p), B); le("C.2b d3", D3, 1, (b, k, p), B); cnt += 2
    for k in range(1, 4):
        for a in range(k, 8):
            for p in range(a - 1, 12):
                U = (log(0.02) if p == a-1 else log(0.001)) + E(p)
                le("C.7 U d3", D3, 2, (k, a, p), U); cnt += 1
        for m in range(k, 7):
            for p in range(m + 1, 12):
                le("C.7 delta d3", D3, 1, (k, m, p), log(0.0041) + (p-m-1)*log(4) + E(m)); cnt += 1
    # ---------------- Part 2: the recursion for o with the derived bounds (d = 4)
    def lam(x):  # log of -log(1-2 o), x = log o
        o = exp(x) if x > -700 else 0.0
        return log(-log(1 - 2*o)) if o > 1e-12 else x + log(2)
    def S_of(ld):  # upper bound of S from d (1.2 (b))
        if ld > log(0.1): bad("start d > 1/10")
        return log(0.54) + ld
    ob = S_of(D[(0, (1, 1, 4, 4))])
    for j in range(0, 4):
        k, p = 1 + j, 4 + 2*j
        claim = log(0.142) + 2*4**j*L
        if ob > claim + 1e-9: bad("C.3 claim", q, j, ob, claim)
        if p + 2 > 13 or k + 1 > 6: break
        x = 4*ob + 2*exp(D[(0, (k, k, p, p))]) + exp(D[(1, (k+1, k, p, p))])
        g = lam(x)
        for pp in (p, p+1):
            g = lse(log(3) + g, D[(2, (k+1, k+1, pp-1, pp))])
            g = lse(log(3) + g, D[(3, (k+1, k+1, pp+1, pp-1))])
        ob = g            # o <= g
        cnt += 1
    # C.7 recursion
    for k in (1, 2, 3):
        ob = log(0.142) + 2*4**(k-1)*L
        m = k
        while True:
            p = k + m + 2
            claim = log(0.142) + 2**(k+m-1)*L
            if ob > claim + 1e-9: bad("C.7 claim", q, k, m, ob, claim)
            if p + 2 > 13 or m + 2 > 7: break
            x = 4*ob + 2*exp(D[(1, (k, m, p, p))]) + exp(D[(1, (k, m+1, p, p))])
            g = lam(x)
            for pp in (p, p+1):
                g = lse(log(3) + g, D[(2, (k, m+2, pp-1, pp))])
                g = lse(log(3) + g, D[(3, (k, m+2, pp+1, pp-1))])
            ob = g; m += 2; cnt += 1
print("claims compared with the mechanical derivation:", cnt)

# Part 3: the scalar inequalities as printed
def chk(name, a, b):
    if not a <= b + 1e-15: bad(name, a, b)
chk("-log(1-2o) <= 2.2 o at o = 0.08", -log(1-0.16)/0.08, 2.2)
chk("4.04/50 <= 0.081", 4.04/50, 0.081)
chk("8.2/50 <= 2.03*0.081", 8.2/50, 2.03*0.081)
chk("8.2/100 <= 1/10", 0.082, 0.1)
chk("0.6*8.2^2 <= 40.4", 0.6*8.2**2, 40.4)
chk("40.4/2500 <= 0.0162", 40.4/2500, 0.0162)
chk("0.6*2.006^2 <= 2.42; /2500 <= 0.001", 0.6*2.006**2/2500, 0.001)
chk("2+0.6*eta <= 2.03", 2+0.6*0.0162/4, 2.03)
chk("0.6*(2.03*0.0162)^2 <= 0.00065", 0.6*(2.03*0.0162)**2, 0.00065)
chk("0.6*(2.03*0.00065)^2 <= 0.00065", 0.6*(2.03*0.00065)**2, 0.00065)
chk("d=3: 0.6*4.04^2/2500 <= 0.004", 0.6*4.04**2/2500, 0.004)
chk("d=3: 0.6*0.004^2 <= 0.00065", 0.6*0.004**2, 0.00065)
chk("1.2*0.0162^2+0.00065 <= 0.001", 1.2*0.0162**2+0.00065, 0.001)
s = sum(4.0**(-i)*4.0**(-(2**i-1)) for i in range(1, 8))
chk("sum <= 0.064", s, 0.064)
chk("0.0162+0.001*0.064 <= 0.0164", 0.0162+0.001*0.064, 0.0164)
chk("0.0041*64 <= 0.263", 0.0041*64, 0.263)
chk("0.263/4 <= 1/10", 0.263/4, 0.1)
chk("0.54*0.263 <= 0.1421", 0.54*0.263, 0.14203)
chk("0.54*0.0041*64 <= 0.142", 0.54*0.0041*64, 0.142)
chk("0.142/4 <= 0.08", 0.142/4, 0.08)
chk("max 4^(j-2^j) <= 1/4", max(4.0**(j-2**j) for j in range(10)), 0.25)
chk("3*0.263/4 <= 0.2", 3*0.263/4, 0.2)
chk("e^0.2*0.142^4 <= 0.0005", exp(0.2)*0.142**4, 0.0005)
chk("2.2*0.0005 <= 0.0011", 2.2*0.0005, 0.0011)
chk("5.03*0.00065 <= 0.0033", 5.03*0.00065, 0.0033)
chk("9*0.0033+0.0033/256 <= 0.03", 9*0.0033+0.0033/256, 0.03)
chk("81*0.0011+0.03 <= 0.142", 81*0.0011+0.03, 0.142)
chk("C.5: 4*0.54*15.25/50 <= 0.7", 4*0.54*15.25/50, 0.7)
chk("C.5: 4*0.54*3.03*0.081 <= 0.54", 4*0.54*3.03*0.081, 0.54)
chk("C.5: sum", 0.54*sum(0.5**(2**i-1) for i in range(8)), 1.1)
# C.7
chk("0.6*4.04^2 <= 10", 0.6*4.04**2, 10)
chk("0.1/25 <= 0.004", 0.1/25, 0.004)
chk("0.6*(2.03*0.02)^2 <= 0.001", 0.6*(2.03*0.02)**2, 0.001)
chk("0.6*(2.03*0.001)^2 <= 0.001", 0.6*(2.03*0.001)**2, 0.001)
chk("2*0.6*0.02^2+0.001 <= 0.0015", 1.2*0.02**2+0.001, 0.0015)
chk("0.004+0.0015*0.064 <= 0.0041", 0.004+0.0015*0.064, 0.0041)
chk("max_k 4^{k+1} 2^{-2^k} <= 4", max(4.0**(k+1)*2.0**(-2**k) for k in range(1, 9)), 4)
chk("3*0.0041*4 <= 0.05", 3*0.0041*4, 0.05)
chk("e^0.05*0.142^4 <= 0.00043", exp(0.05)*0.142**4, 0.00043)
chk("2.2*0.00043 <= 0.00095", 2.2*0.00043, 0.00095)
chk("5.03*0.001 <= 0.0051", 5.03*0.001, 0.0051)
chk("9*0.0051+0.0051/256 <= 0.046", 9*0.0051+0.0051/256, 0.046)
chk("81*0.00095+0.046 <= 0.142", 81*0.00095+0.046, 0.142)
# consequences
chk("0.34 <= log(2)/2", 0.34, log(2)/2)
chk("Theorem 3 region: 10^{-3} <= (log 2/10)/64", 1e-3, log(2)/10/64)
print("ALL OK" if ok else "FAILED")
