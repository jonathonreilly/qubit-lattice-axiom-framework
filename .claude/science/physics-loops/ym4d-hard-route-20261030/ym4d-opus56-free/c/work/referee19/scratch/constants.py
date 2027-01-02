# Independent replay of every numerical induction in Sections 1-3, 6, 7 and Appendix C.
# Works with logarithms (natural) of upper bounds.  Only the lemmas 1.2, 1.3, C.1, (Cc) are used as rules.
from math import log, exp, sqrt, pi, inf
import sys

bad = []
n_checks = 0
worst = {}
def chk(name, lhs, rhs):
    """lhs <= rhs ?"""
    global n_checks
    n_checks += 1
    r = lhs / rhs if rhs != 0 else inf
    if r > worst.get(name, -inf): worst[name] = r
    if not (lhs <= rhs * (1 + 1e-12)): bad.append((name, lhs, rhs))
def chkl(name, llhs, lrhs):
    """compare logs"""
    global n_checks
    n_checks += 1
    r = llhs - lrhs
    if r > worst.get(name, -inf): worst[name] = r
    if not (llhs <= lrhs + 1e-12): bad.append((name, llhs, lrhs))

# ---------- Lemma 1.2: worst case over spectra with S' <= min(S,S^2) : exact sup
def Smax(d):   # largest S<1 with (1+S)^2/(1+S^2) = e^d
    c = exp(d) - 1        # 2S/(1+S^2) = c
    return (1 - sqrt(1 - c * c)) / c
for i in range(1, 2001):
    d = 0.1 * i / 2000
    S = Smax(d)
    chk('1.2(b) S<=0.54 d', S, 0.54 * d)
    chk('1.2(c) d2<=0.6 d^2', 2 * log(1 + S * S), 0.6 * d * d)

# ---------- Theorem 1
for i in range(1, 1001):
    e = 0.01 * i / 1000
    h1 = 2 * e + 0.6 * e * e
    h2 = 2 * h1 + 0.6 * h1 * h1
    h3 = 2 * h2 + 0.6 * h2 * h2
    chk('T1 step2', h1, 2.006 * e); chk('T1 step3', h2, 4.04 * e); chk('T1 step4', h3, 8.2 * e)
    chk('T1 step4 domain', h3, 0.1); chk('T1 step5', 0.6 * h3 * h3, 50 * e * e)
    chk('C.2 c2', 0.6 * h1 * h1, 2.42 * e * e); chk('C.2 c3', 0.6 * h2 * h2, 10 * e * e)
    chk('C.6b sum', 4 * 0.54 * (e + h1 + h2 + h3), 33 * e)
    # C.6 (b) case k=1
    dj = e + 0.3 * e * e
    chk('C.6b Sj(M)', 0.54 * dj, 0.55 * e)
    chk('C.6b Sj(EiM)', 0.54 * 0.6 * e * e, 0.01 * e)
    chk('C.6b u(Noo)<=4u', 2 * (e + 0.54 * 0.6 * e * e) + 2 * 0.54 * dj, 4 * e)
for f in range(2, 5):
    chk('C.6b closing', 2.16 + 25 * (4 ** (f - 1) - 1) * 4, 25 * (4 ** f - 1))
for f in range(1, 5):
    chk('C.6b half', 33, 25 * (4 ** f - 1) / 2) if f > 0 else None

# ---------- 2.2, 2.3
z0 = 2.0 ** -10
chk('2.2 zeta1', 0.6 * (2 * z0 + 0.6 * z0 * z0) ** 2, 2.5 * z0 * z0)
chk('2.2 8zeta1', 8 * 2.5 * z0 * z0, 2e-5)
chk('2.3', 50 * (2e-5 + 128 * 3e-5), 0.2)
chk('T2 rate', 0.8, log(5) / 2); chk('T2 rate23', 1.6, log(5))

# ---------- Lemma 3.1 in logs: eps_i <= 5^{-2^i}/50
L5 = log(5)
def lse(*a):
    m = max(a); return m + log(sum(exp(x - m) for x in a))
for b in range(1, 9):
    M = 2 ** b
    i = b - 1
    lp = {i: log(4.04 / 50) - L5 * 2 ** i}
    chk('3.1a p_i<=0.017', exp(lp[i]), 0.017)
    for l in range(i, i + 14):
        chk('3.1a p<=0.02', exp(lp[l]), 0.02)
        lp[l + 1] = log(0.6) + 2 * lse(log(2) + lp[l], log(0.6) + 2 * lp[l])
        chkl('3.1a p_l', lp[l + 1], log(0.084) - L5 * 2 ** (l + 1))
    ls = {}
    for k in range(b, b + 12):
        s1 = log(0.54) + lp[k]
        s2 = log(0.54) + lse(log(2) + lp[k], log(0.6) + 2 * lp[k])
        s3 = 2 * (log(0.54) + lp[k - 1])
        ls[k] = max(s1, s2, s3)
        chkl('3.1a s_k', ls[k], -L5 * 2 ** k)
    # (b)
    D = -L5 * M - log(50)            # D_{b+1}
    for k in range(b, b + 11):
        chkl('3.1b', D, k * log(4) - L5 * M)
        D = lse(log(4) + D, log(6) - L5 * 2 ** (k + 1))
    # (c)
    if M >= 8:
        D = log(2.006 / 50) - L5 * M / 2     # D_b(M/2)
        for k in range(b, b + 11):
            d2 = lse(log(2) + D, log(2) - L5 * 2 ** k)
            if M >= 4 * k:
                chkl('3.1c d2', d2, log(0.06) + k * log(4) - L5 * M / 2)
                chkl('3.1c domain', d2, log(0.1))
                chk('3.1c mu1', exp((2 / M) * (log(0.54) + d2)), 0.4)
            D = lse(log(4) + D, log(6) - L5 * 2 ** k)
# Lemma 3.2
for i in range(1, 1000):
    s = 5.0 ** -4 * i / 1000
    chk('3.2', 1 - 3 * s, (1 - s) / (1 + s) ** 2)
chk('3.2 rho', log(4), 4 * (log(5) - 1))
for R in range(8, 200): chk('1-rho', 0.9 / R, 1 - exp(-1.0 / R))
# 6.5
chk('6.5 quotient', 0.688, 0.55 / -log(0.45))
chk('6.5 kappa', 0.45, 1 - 0.5 / 0.95 - 1e-3)
chk('7.3 rate23', 0.008, 0.0693 / 8); chk('7.3 rate01', 0.01, 0.069 / 5.66)

# ---------- Appendix C : C.3, C.4, (Ce), C.7(c) steps 1 and 2.  d = 3 and 4
def appC(d, q, K, c=dict(x0=0.02, x=0.004, y=0.001, y2=3e-6, v1=0.0041, v0=0.0201, o=0.01, ce=0.036,
                          xl=0.035, vl=0.036, cf=0.037)):
    lq = log(q)
    def Q(p): return lq * 2 ** p       # log q_p
    f1 = d - 1
    cc = {1: 0.6, 2: 2.42, 3: 10.0}
    X = {}; Yp = {}; V = {}
    for k in range(1, K + 1):
        x = Q(k - 1) - log(50)
        for m in range(k - 1, 2 * K + 3):
            X[k, m] = x
            chkl('C.3a', x, (log(c['x0']) if m == k - 1 else log(c['x'])) + Q(m))
            x = log(cc[f1]) + 2 * x
        for m in range(k, 2 * K + 3):
            y = X[k, m - 1]
            for p in range(m - 1, m + 2 * K + 4):
                Yp[k, m, p] = y
                lim = c['x0'] if p == m - 1 else c['y'] if p == m else c['y2']
                chkl('C.3b', y, log(lim) + Q(p))
                y = log(cc[d - 2]) + 2 * y
        for m in range(max(1, k - 1), 2 * K + 2):
            v = X[k, m]
            for p in range(m + 1, m + 2 * K + 3):
                V[k, m, p] = v
                chkl('C.3c', v, log(c['v1'] if m >= k else c['v0']) + (p - m - 1) * log(4) + Q(m))
                if d == 4:
                    t1 = log(0.6) + 2 * Yp[k, m + 1, p - 1]          # d_2[k,m+1;p,p]
                    t2 = Yp[k, m + 1, p]                              # d_3[k,m+1;p+1,p]
                    v = lse(log(4) + v, log(2) + t1, t2)
                else:
                    v = lse(log(2) + v, Yp[k, m + 1, p])
    # C.4 with the *claimed* bounds as induction hypothesis
    def claim(k, m): return log(c['o']) + lq * 2 ** (k + m - 1)
    def lo_to_g(lo): return lo + log(2.2)
    chkl('C.4 start1', log(0.54 * 0.6 / 2500) + 2 * lq, claim(1, 1))
    chkl('C.4 start2', log(0.54) + V[1, 1, 2], claim(1, 1))
    chkl('C.4 start3', log(0.54) + V[1, 1, 3], claim(1, 1))
    for k in range(1, K + 1):
        for m in range(k, K + 1):
            if k + m < 3: continue
            last = None
            for p in range(max(k, m), k + m + 1):
                d1 = exp(V[k, m - 1, p])
                chk('C.4 d1<=0.0804..0.1', d1, 0.1)
                lo = 2 * claim(k, m - 1) + d1
                chkl('C.4 (Cd)', lo, log(1.2e-4) + lq * 2 ** (k + m - 1))
                chkl('C.4 (i)', lo, claim(k, m))
                last = lo
            g = lo_to_g(last)
            y = Yp[k, m, k + m - 1]
            g2 = lse(log(9) + g, log(5.006) + y) if d == 4 else lse(log(3) + g, y)
            chkl('C.4 (ii)', g2, claim(k, m))
            if m == k:
                g = g2 if False else (lse(log(9) + lo_to_g(log(1.2e-4) + lq * 2 ** (2 * k - 1)), log(5.006) + Yp[k, k, 2 * k - 1]) if d == 4
                                      else lse(log(3) + lo_to_g(log(1.2e-4) + lq * 2 ** (2 * k - 1)), Yp[k, k, 2 * k - 1]))
                g = lse(log(9) + g, log(5.006) + Yp[k, k, 2 * k]) if d == 4 else lse(log(3) + g, Yp[k, k, 2 * k])
                chkl('(Ce)', g, log(c['ce']) + lq * 2 ** (2 * k - 1))
    chkl('(Ce) k=1', log(0.54) + V[1, 1, 4], log(c['ce']) + 2 * lq)
    # C.7 (c)
    for k in range(1, K + 1):
        for j in range(0, 8):
            s = j / 8.0
            ratio = 1 + s        # L = ratio * 2^k n_0
            # step 1
            diN = X[k, k]
            S0E = log(0.54 / 50) + Q(k)
            h = {3: 2.006, 4: 4.04}[d]
            d0N = log(0.6) + 2 * (log(h / 50) + Q(k - 1))
            S0N = log(0.54) + d0N
            xl = lse(log(2) + diN, log(2) + S0E, log(2) + S0N)
            XL = {}
            for m in range(k, 2 * K + 4):
                XL[m] = xl
                chkl('C.7 xL', xl, log(c['xl']) + Q(m)); chk('C.7 xL domain', exp(xl), 0.01)
                xl = log(cc[f1]) + 2 * xl
            YL = {}
            for m in range(k + 1, 2 * K + 3):
                y = XL[m - 1]
                for p in range(m - 1, m + 2 * K + 6):
                    YL[m, p] = y
                    if p == m: chkl('C.7 yL_m', y, log(0.003) + Q(p))
                    if p > m: chkl('C.7 yL_p', y, log(3e-5) + Q(p))
                    y = log(cc[d - 2]) + 2 * y
            VL = {}
            for m in range(k, K + 1):
                v = XL[m]
                for p in range(m + 1, m + 2 * K + 4):
                    VL[m, p] = v
                    chkl('C.7 vL', v, log(c['vl']) + (p - m - 1) * log(4) + Q(m))
                    if d == 4: v = lse(log(4) + v, log(2 * 0.6) + 2 * YL[m + 1, p - 1], YL[m + 1, p])
                    else: v = lse(log(2) + v, YL[m + 1, p])
            # step 2
            def lX(m): return lq * 2 ** (m - 1) * ratio * 2 ** k
            ok = log(c['ce']) + lq * 2 ** (2 * k - 1); ok1 = log(c['o']) + lq * 2 ** (2 * k)
            S0 = 0.54 * exp(V[k, k, 2 * k + 2])
            chk('C.7 S0<=0.009', S0, 0.009)
            chkl('(Cf) start', (1 - s) * ok + s * ok1 + log(1 + S0), log(c['cf']) + lX(k))
            for m in range(k + 1, K + 1):
                dd = exp(VL[m - 1, k + m + 1]); chk('C.7 d1<=0.144', dd, 0.144)
                lo = 2 * (log(c['cf']) + lX(m - 1)) + dd
                g = lo + log(2.2)
                g2 = lse(log(9) + g, log(5.006) + YL[m, k + m]) if d == 4 else lse(log(3) + g, YL[m, k + m])
                chkl('(Cf) step', g2, log(c['cf']) + lX(m))

for d in (3, 4):
    for q in (0.5, 0.49, 0.3, 0.1, 0.01, 1e-4):
        appC(d, q, 9)
print('checks', n_checks, 'violations', len(bad))
for b_ in bad[:10]: print('  VIOLATION', b_)
for k_ in sorted(worst): print('  %-24s worst %.6g' % (k_, worst[k_]))

# controls : lower single constants, count violations
base = dict(x0=0.02, x=0.004, y=0.001, y2=3e-6, v1=0.0041, v0=0.0201, o=0.01, ce=0.036, xl=0.035, vl=0.036, cf=0.037)
for key, fac in (('x', 0.97), ('y', 0.95), ('v1', 0.97), ('v0', 0.99), ('o', 0.7), ('ce', 0.95), ('xl', 0.95), ('vl', 0.93)):
    bad.clear(); c = dict(base); c[key] *= fac
    appC(4, 0.5, 6, c)
    print('control %-3s x%.2f : violations %d' % (key, fac, len(bad)))
