"""Exact rational block price from the counts printed by walk.cpp.
usage: price.py MARKEDFILE R HVECFILE [beta_num beta_den]
All arithmetic in Fractions. Formulas (see the note):
  S = sum_{n<24} S_n x^n + DS x^24 T,   Z = sum_{n<2R} Z_n x^n + DZ x^(2R) T,
  H = max_V sum_{n<=NCL} 2 V_n x^n + sum_{NCL<n<2R} HC_n x^n + DH x^(2R) T,
  U = S - 48 x^6,  P = Z + U H/(1-2U),  T = (1+w+w^2)/(1-alpha w^3), w = 25 x^2.
"""
import sys
from fractions import Fraction as Q

def load(markedfile, hvecfile):
    rev = {}; node = {}; links = []
    for l in open('classes.out'):
        f = l.split()
        if f[0] == 'REV': rev[int(f[1])] = int(f[2]); node[int(f[1])] = int(f[4])
        else: links.append(list(map(int, f[2:])))
    C = {}; Dord = {}
    for l in open('ord.out'):
        f = l.split(); a = int(f[1]); i = f.index('C'); j = f.index('Dord')
        C[a] = {n: int(v) for n, v in zip(range(2, 2+j-i-1), f[i+1:j])}
        Dord[a] = {k: int(v) for k, v in zip(range(1, 100), f[j+1:])}
    D0 = {}; N0 = {}
    for l in open(markedfile):
        f = l.split(); a = int(f[1]); i = f.index('D'); j = f.index('N0')
        D0[a] = {k: int(v) for k, v in zip(range(1, 100), f[i+1:j])}
        N0[a] = {n: int(v) for n, v in zip(range(2, 100), f[j+1:])}
    V = []; ncl = None; zero = set()
    for l in open(hvecfile):
        f = l.split()
        if f[0] == 'V':
            V.append({n: int(v) for n, v in zip(range(2, 100), f[1:])}); ncl = 1+len(f[1:])
        elif f[0] == 'L':
            zero.add(tuple(map(int, f[f.index('ZERO')+1:])))
    assert len(rev) == 192 and len(links) == 32 and len(C) == 192 and len(D0) == 192
    for a in rev: assert rev[rev[a]] == a
    for L in links: assert len(set(L)) == 12 and set(rev[a] for a in L) == set(L)
    nodes = {}
    for a, v in node.items(): nodes.setdefault(v, []).append(a)
    assert all(len(v) == 6 for v in nodes.values())
    return dict(rev=rev, nodes=nodes, links=links, C=C, Dord=Dord, D0=D0, N0=N0, V=V, ncl=ncl, zero=zero)

def coefficients(d, R, LORD=12):
    rev, nodes, links = d['rev'], d['nodes'], d['links']
    def root_max(f):       # f(a) = rooted count at arc a; returns the S/Z-type coefficient
        sel = max(2*sum(f(a) for a in arcs) for arcs in nodes.values())
        uns = max(sum(f(a) for a in L) for L in links)
        return max(sel, uns)
    def tail_max(D):       # D(a) = collision count; Cauchy-Schwarz + AM-GM
        sel = max(sum(D(a)+D(rev[a]) for a in arcs) for arcs in nodes.values())
        uns = max(sum(D(a) for a in L) for L in links)
        return max(sel, uns)
    S = {n: root_max(lambda a: d['C'][a][n]) for n in range(2, 2*LORD)}
    DS = tail_max(lambda a: d['Dord'][a][LORD])
    Z = {n: root_max(lambda a: d['N0'][a][n]) for n in range(2, 2*R)}
    DZ = tail_max(lambda a: d['D0'][a][R])
    HC = {n: 2*max(sum(d['D0'][a][n//2] for a in L) for L in links) for n in range(d['ncl']+1, 2*R) if n % 2 == 0}
    DH = 2*max(sum(d['D0'][a][R] for a in L) for L in links)
    assert all(S[n] == 0 for n in S if n % 2) and all(Z[n] == 0 for n in Z if n % 2)
    assert S[6] == 336 and Z[6] == 48
    return S, DS, Z, DZ, HC, DH

def rho_of(beta):
    return Q(2, 3)*(1 + beta*beta/24)

def prices(x, co, d, R, rho, LORD=12):
    S, DS, Z, DZ, HC, DH = co
    alpha = 1 - 3*(1-rho)/625
    w = 25*x*x
    den = 1 - alpha*w**3
    assert den > 0
    T = (1+w+w*w)/den
    s = sum(c*x**n for n, c in S.items()) + DS*x**(2*LORD)*T
    z = sum(c*x**n for n, c in Z.items()) + DZ*x**(2*R)*T
    hlow = max(sum(2*c*x**n for n, c in v.items()) for v in d['V'])
    h = hlow + sum(c*x**n for n, c in HC.items()) + DH*x**(2*R)*T
    u = s - 48*x**6
    assert 0 < 2*u < 1
    p = z + u*h/(1-2*u)
    return dict(T=T, S=s, Z=z, H=h, U=u, P=p)

def r_upper(beta, terms=12):
    """upper bound for r = (beta/4) A_2/A_1, A_n = sum_j n! t^j/(j!(n+j)!), t = beta^2/4"""
    t = beta*beta/4
    def A(n, upper):
        s = Q(0); term = Q(1)
        for j in range(terms):
            s += term; term = term*t/((j+1)*(n+j+1))
        if upper: s += term/(1 - t/((terms+1)*(n+terms+1)))
        return s
    return (beta/4)*A(2, True)/A(1, False)

def r_lower(beta, terms=12):
    t = beta*beta/4
    def A(n, upper):
        s = Q(0); term = Q(1)
        for j in range(terms):
            s += term; term = term*t/((j+1)*(n+j+1))
        if upper: s += term/(1 - t/((terms+1)*(n+terms+1)))
        return s
    return (beta/4)*A(2, False)/A(1, True)

def exp_lower(L, deg=7):   # e^{-L} >= odd-degree alternating truncation, 0 < L < 1
    s = Q(0); term = Q(1)
    for k in range(deg+1):
        s += term; term = -term*L/(k+1)
    return s

def certify(beta, x, co, d, R, verbose=True, rho=None, P0=None):
    """KP certificate: 2U < 1, alpha w^3 < 1 (asserted in prices), P + b < P0 and
    r(beta) <= x exp(-kappa P0), with b = x^14, c = P0, a = c - b, s = rho P0, v = P0."""
    if rho is None: rho = rho_of(beta)
    assert rho >= rho_of(beta)
    kappa = 2 + Q(7, 10)*(1+rho)
    pr = prices(x, co, d, R, rho)
    b = x**14
    if P0 is None: P0 = pr['P'] + 2*b
    assert pr['P'] + b < P0
    lhs = r_upper(beta); rhs = x*exp_lower(kappa*P0)
    ok = lhs <= rhs
    pr['P0'] = P0
    if verbose:
        print("beta", float(beta), "x", float(x), "rho", rho, "kappa", kappa)
        for k in ('T', 'S', 'Z', 'H', 'U', 'P'): print("  %s = %.10f" % (k, float(pr[k])))
        print("  r_upper(beta) = %.12f   x exp(-kappa P0) >= %.12f   margin %.3e  ->" % (float(lhs), float(rhs), float(rhs-lhs)), "PASS" if ok else "FAIL")
    return ok, pr

if __name__ == '__main__':
    mf, R, hf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    d = load(mf, hf); co = coefficients(d, R)
    S, DS, Z, DZ, HC, DH = co
    print("S_n", {n: c for n, c in S.items() if c}, "DS", DS)
    print("Z_n", {n: c for n, c in Z.items() if c}, "DZ", DZ)
    print("H maximal vectors", d['V']); print("HC", HC, "DH", DH)
    beta = Q(int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else Q(4, 5)
    best = None
    for k in range(19500, 20001, 5):
        x = Q(k, 100000)
        try:
            ok, pr = certify(beta, x, co, d, R, verbose=False)
        except AssertionError:
            continue
        rho = rho_of(beta); kappa = 2 + Q(7, 10)*(1+rho)
        m = x*exp_lower(kappa*(pr['P']+2*x**14)) - r_upper(beta)
        if best is None or m > best[0]: best = (m, x)
    print("best x", best[1], "margin", float(best[0]))
    certify(beta, best[1], co, d, R)
