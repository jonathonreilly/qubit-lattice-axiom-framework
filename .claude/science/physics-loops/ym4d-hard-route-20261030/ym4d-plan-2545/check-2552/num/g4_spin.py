# G4: the spin control of the source, section 5.1 and (S16).
# Part A: exact rational arithmetic, small systems, two independent data paths:
#   (i) brute-force enumeration of all periodic paths, conditional expectations from the joint law;
#   (ii) the closed forms of the source ((S16), m, the centred ratio).
# Part B: the limits claimed (mesh first, then P -> infinity with N = P^2, eps = P^-4), 60 digits.
# Part C: the product with a second independent chain and mark (the "wave" tensoring), exact.
# Failure criterion (fixed before the run): any exact mismatch in A or C; in B, P(1-s_1) not approaching 4T,
# or the centred retention not decreasing to 0, or J_ell not approaching 1.
import itertools
from fractions import Fraction as Fr
import mpmath as mp

def chain_exact(Nsp, L, n, lam, s0, extra=None):
    """Nsp spins, one-step factor lam = p - q per spin, 2L steps, flip-all mark at step (s0, s0+1).
    Returns exact S, Y (uncentred), one-row prediction m (as a set of values), by path enumeration."""
    p, q = (1 + lam) / 2, (1 - lam) / 2
    states = list(itertools.product((0, 1), repeat=Nsp))
    def u1(a, b): return p if a == b else q
    def U(x, y):
        w = Fr(1)
        for a, b in zip(x, y): w *= u1(a, b)
        return w
    def flip(y): return tuple(1 - a for a in y)
    T = 2 * L
    tx, tz, tr_ = (-n) % T, (L - n) % T, L % T
    Z = Fr(0); num_xz = {}; den_xz = {}; num_xr = {}; den_xr = {}; num_x = {}; den_x = {}
    Ucache = {(x, y): U(x, y) for x in states for y in states}
    for path in itertools.product(states, repeat=T):
        w = Fr(1)
        for t in range(T):
            w *= Ucache[(path[t], path[(t + 1) % T])]
        mark = Ucache[(path[s0], flip(path[s0 + 1]))] / Ucache[(path[s0], path[s0 + 1])]
        Z += w
        for key, num, den in (((path[tx], path[tz]), num_xz, den_xz), ((path[tx], path[tr_]), num_xr, den_xr), ((path[tx],), num_x, den_x)):
            num[key] = num.get(key, 0) + w * mark; den[key] = den.get(key, 0) + w
    Y = sum(num_xz[k_] ** 2 / den_xz[k_] for k_ in den_xz) / Z
    S = sum(num_xr[k_] ** 2 / den_xr[k_] for k_ in den_xr) / Z
    ms = {num_x[k_] / den_x[k_] for k_ in den_x}
    return S, Y, ms

print("Part A: exact, path enumeration against the closed forms")
okA = True
for (Nsp, L, n, lam, s0) in ((1, 4, 1, Fr(1, 2), 0), (1, 4, 1, Fr(9, 10), 1), (1, 5, 2, Fr(2, 3), 0), (2, 3, 1, Fr(3, 4), 0), (2, 4, 1, Fr(1, 2), 1), (3, 2, 1, Fr(4, 5), 0)):
    S, Y, ms = chain_exact(Nsp, L, n, lam, s0)
    a_ = lam ** (L - n); b_ = lam ** (L + n)                 # shorter and longer empty eigenvalues
    one_minus_s1 = 4 * b_ * (a_ - b_) / ((1 - b_ ** 2) * (1 + a_ * b_))
    s1 = 1 - one_minus_s1
    pl, ql = (1 + lam ** L) / 2, (1 - lam ** L) / 2
    plv, qlv = (1 + b_) / 2, (1 - b_) / 2; pmv, qmv = (1 + a_) / 2, (1 - a_) / 2
    s1_first = (qlv ** 2 * pmv / plv + plv ** 2 * qmv / qlv) / (pl ** 2 + ql ** 2)
    m_formula = ((1 - lam ** (2 * L)) / (1 + lam ** (2 * L))) ** Nsp
    cen = (S - m_formula ** 2) / (Y - m_formula ** 2) if Y != m_formula ** 2 else None
    cen_formula = (s1 ** Nsp - m_formula ** 2) / (1 - m_formula ** 2)
    ok = (Y == 1) and (S == s1 ** Nsp) and (s1 == s1_first) and (ms == {m_formula}) and (cen == cen_formula)
    okA &= ok
    print("  N=%d 2L=%d n=%d lam=%s step=%d : Y=%s  S=%s  s1^N=%s  m=%s  centred ratio=%s  -> %s"
          % (Nsp, 2 * L, n, lam, s0, Y, S, s1 ** Nsp, m_formula, cen, "match" if ok else "MISMATCH"))

print("Part B: limits, mesh limit taken first (v = T exactly), then P -> infinity; N = P^2, eps = P^-4")
mp.mp.dps = 60
okB = True
for Tphys in (mp.mpf('0.25'), mp.mpf(1), mp.mpf(4)):
    prev = None
    for P in (20, 100, 1000, 10000, 100000):
        P_ = mp.mpf(P); eps = P_ ** -4; N = P * P; l = P_ / 2; v = Tphys
        a_ = mp.exp(-2 * eps * (l - v)); b_ = mp.exp(-2 * eps * (l + v))
        oms1 = 4 * b_ * (a_ - b_) / ((1 - b_ ** 2) * (1 + a_ * b_))
        s1N = mp.exp(N * mp.log1p(-oms1))
        m_ = mp.exp(N * mp.log((1 - mp.exp(-2 * eps * P_)) / (1 + mp.exp(-2 * eps * P_))))
        cen = (s1N - m_ ** 2) / (1 - m_ ** 2)
        # J_ell for the uncentred flip with c = 1, ell = 1: sum over the number j of equal coordinates
        ql = (1 - mp.exp(-2 * eps * l)) / 2; pl = 1 - ql
        pi_eq = ql ** 2 / (pl ** 2 + ql ** 2)
        qm = (1 - a_) / 2; qp = (1 - b_) / 2; pm = 1 - qm; pp = 1 - qp
        Jl = mp.mpf(0); ell = mp.mpf(1)
        for j in range(0, 6):                                 # the binomial tail beyond j = 5 is below 1e-30 here
            wj = mp.binomial(N, j) * pi_eq ** j * (1 - pi_eq) ** (N - j)
            hc = mp.exp((N - j) * mp.log(qm / qp) + j * mp.log(pm / pp))
            Jl += wj * ell / (ell + hc)
        tail = 1 - sum(mp.binomial(N, j) * pi_eq ** j * (1 - pi_eq) ** (N - j) for j in range(0, 6))
        mineig = mp.exp(-2 * eps * v * N)
        print("  T=%s P=%6d : P(1-s1)=%s  s1^N=%s  m=%s  centred retention=%s  J_1 in [%s, %s]  min eig of U_v=%s"
              % (mp.nstr(Tphys, 3), P, mp.nstr(P_ * oms1, 10), mp.nstr(s1N, 6), mp.nstr(m_, 3), mp.nstr(cen, 6), mp.nstr(Jl, 12), mp.nstr(Jl + tail, 12), mp.nstr(mineig, 12)))
        if prev is not None and not (cen <= prev + mp.mpf(10) ** -40): okB = False
        prev = cen
    okB &= abs(P_ * oms1 - 4 * Tphys) < mp.mpf('1e-3') * Tphys and cen < mp.mpf('1e-100') and Jl > 1 - mp.mpf('1e-20')

print("Part C: product of the spin chain with a second independent chain carrying its own mark, exact")
def two_chain(L, n, lam1, lam2, s0, obs2):
    # system 1: one spin with flip mark; system 2: one two-state chain with mark obs2(y_s0) (a function of one row)
    p1, q1 = (1 + lam1) / 2, (1 - lam1) / 2; p2, q2 = (1 + lam2) / 2, (1 - lam2) / 2
    T = 2 * L; tx, tz, tr_ = (-n) % T, (L - n) % T, L % T
    def stat(marks):
        Z = Fr(0); nz = {}; dz = {}; nr = {}; dr = {}
        for path in itertools.product(range(4), repeat=T):
            w = Fr(1); 
            for t in range(T):
                a, b = path[t], path[(t + 1) % T]
                w *= (p1 if (a & 1) == (b & 1) else q1) * (p2 if (a >> 1) == (b >> 1) else q2)
            mk = Fr(1)
            a, b = path[s0], path[s0 + 1]
            if 'flip' in marks: mk *= (q1 / p1) if (a & 1) == (b & 1) else (p1 / q1)
            if 'obs' in marks: mk *= obs2[path[s0] >> 1]
            Z += w
            for key, num, den in (((path[tx], path[tz]), nz, dz), ((path[tx], path[tr_]), nr, dr)):
                num[key] = num.get(key, 0) + w * mk; den[key] = den.get(key, 0) + w
        return sum(nr[k_] ** 2 / dr[k_] for k_ in dr) / Z, sum(nz[k_] ** 2 / dz[k_] for k_ in dz) / Z
    return stat(('flip', 'obs')), stat(('flip',)), stat(('obs',))
(Sb, Yb), (Sf, Yf), (So, Yo) = two_chain(3, 1, Fr(3, 4), Fr(1, 3), 0, (Fr(1), Fr(-1)))
okC = (Sb == Sf * So) and (Yb == Yf * Yo)
print("  S(product mark)=%s = S(flip)*S(obs)=%s ; Y(product)=%s = %s ; S/Y: flip %s, obs %s, product %s -> %s"
      % (Sb, Sf * So, Yb, Yf * Yo, Sf / Yf, So / Yo, Sb / Yb, "match" if okC else "MISMATCH"))
print("criterion", "NOT met" if (okA and okB and okC) else "MET (failure)")
