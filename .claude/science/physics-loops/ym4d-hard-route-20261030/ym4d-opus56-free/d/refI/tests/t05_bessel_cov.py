# Referee I: (4.4) and the Bessel ratio bound; Lemma A.4 on cycles of O(4) spins (exact character sums);
# E phi^2 for rho_eps; the limit value of Phi_G(4n).
import math, random

def ratios(y, jmax):
    # R_nu = I_{nu+1}(y)/I_nu(y), nu = 0..jmax, by backward recurrence R_{nu-1} = 1/(2 nu / y + R_nu)
    top = jmax + 60 + int(6 * math.sqrt(y) + y)
    R = 0.0
    out = [0.0] * (jmax + 1)
    for nu in range(top, 0, -1):
        R = 1.0 / (2.0 * nu / y + R)      # this is R_{nu-1}
        if nu - 1 <= jmax: out[nu - 1] = R
    return out

print("Bessel ratio bound and (4.4)")
bad = 0; bad44a = 0; bad44b = 0; m1 = 1e9; m2 = 1e9
for eps in [0.3, 0.2, 0.1, 0.05, 0.02, 0.01, 0.003, 0.001]:
    y = 1 / eps
    J = int(4 * y) + 5
    R = ratios(y, J + 1)
    for nu in range(0, J + 1):
        if R[nu] > math.exp(-math.asinh((nu + 0.5) / y)) * (1 + 1e-13): bad += 1
    lc = 0.0
    for j in range(1, J):
        lc += math.log(R[j])          # c_j = prod_{nu=1}^j I_{nu+1}/I_nu
        if j + 0.5 <= y:
            q = -lc / (eps * j * (j + 2)); m1 = min(m1, q)
            if q < 0.4: bad44a += 1
        else:
            q = -lc * eps; m2 = min(m2, q)
            if q < 0.3: bad44b += 1; print("   eps", eps, "j", j, "-eps log c_j =", q)
print("  violations ratio bound:", bad, " (4.4a):", bad44a, " min of -log c_j/(eps j(j+2)):", round(m1, 4),
      " (4.4b):", bad44b, " min of -eps log c_j beyond 1/eps:", round(m2, 4))

print("moments of rho_eps")
for eps in [0.05, 0.02, 0.01, 0.005]:
    n = 200000; z = s2 = s4 = 0.0
    for i in range(n):
        p = math.pi * (i + 0.5) / n
        w = math.sin(p) ** 2 * math.exp((math.cos(p) - 1) / eps)
        z += w; s2 += w * p * p; s4 += w * p ** 4
    print("  eps", eps, " E phi^2/(3 eps) =", round(s2 / z / (3 * eps), 5), " E phi^4/eps^2 =", round(s4 / z / eps ** 2, 4),
          " rho(1) eps^{3/2} =", round((math.pi / 2) * n / math.pi / z * eps ** 1.5, 4))

print("Lemma A.4 on 4-, 5- and 6-cycles of O(4) spins, random couplings in [0, B]")
JM = 60
def lam(b):
    # eigenvalues of exp(b q.q') : 2 I_{j+1}(b)/b, normalised by j = 0
    if b == 0: return [1.0] + [0.0] * JM
    R = ratios(b, JM + 1)
    out = [1.0]
    for j in range(1, JM + 1): out.append(out[-1] * R[j])
    return out
def dloglam(b, L):
    # d/db log(2 I_{j+1}(b)/b) = I_{j+1}'/I_{j+1} - 1/b = I_{j+2}/I_{j+1} + (j+1)/b - 1/b
    R = ratios(b, JM + 2)
    return [R[j + 1] + j / b for j in range(JM + 1)]
random.seed(5)
worst_hi = -1e9; worst_lo = 1e9; viol = 0; cnt = 0; neg = 0
for trial in range(6000):
    L = random.choice([4, 5, 6]); B = random.choice([0.3, 1, 3, 10])
    b = [max(1e-3, random.random() * B) for _ in range(L)]
    lams = [lam(x) for x in b]
    e1 = 0; e2 = random.randrange(2, L - 1)       # disjoint bonds: bond e joins sites e, e+1
    d1 = dloglam(b[e1], None); d2 = dloglam(b[e2], None)
    W = [(j + 1) ** 2 * math.prod(l[j] for l in lams) for j in range(JM + 1)]
    Z = sum(W)
    m1_ = sum(w * d for w, d in zip(W, d1)) / Z
    m2_ = sum(w * d for w, d in zip(W, d2)) / Z
    cov = sum(w * p * q for w, p, q in zip(W, d1, d2)) / Z - m1_ * m2_
    def two(u, v):
        # E q_u . q_v, u < v : arcs A = bonds u..v-1, B = the rest
        A = [math.prod(lams[k][j] for k in range(u, v)) for j in range(JM + 1)]
        C = [math.prod(lams[k][j] for k in range(L) if not (u <= k < v)) for j in range(JM + 1)]
        num = sum((j + 1) * (j + 2) * (A[j] * C[j + 1] + A[j + 1] * C[j]) for j in range(JM))
        return 0.5 * num / Z
    g = max(two(min(u, v), max(u, v)) for u in (e1, e1 + 1) for v in (e2, (e2 + 1) % L) if u != v) / 4
    share = any(u == v for u in (e1, e1 + 1) for v in (e2, (e2 + 1) % L))
    if share: g = max(g, 0.25)
    cnt += 1
    if cov < -1e-12: neg += 1
    if g > 1e-7:
        worst_hi = max(worst_hi, cov / g ** 2); worst_lo = min(worst_lo, cov / g ** 2)
    if abs(cov) > 24 * g * g + 1e-12: viol += 1
print("  trials", cnt, " violations of |Cov| <= 24 g^2:", viol, " max Cov/g^2:", round(worst_hi, 4), " min:", round(worst_lo, 4), " negative covariances:", neg)

print("Phi_G(4n), larger n")
def PhiG(n, M):
    def P(M3, M4):
        s = 0.0
        for (e1, e2) in ((0, 1), (1, 0), (1, 1)):
            a1 = [math.sin(math.pi * (2 * j + e1) / (2 * n)) ** 2 for j in range(n)]
            a2 = [math.sin(math.pi * (2 * j + e2) / (2 * n)) ** 2 for j in range(n)]
            a4 = [math.sin(math.pi * j / M4) ** 2 for j in range(M4)]
            for u in a1:
                for v in a2:
                    if u + v > 0.25 * math.sinh(20.0 / M3) ** 2 * 4 and M3 > 20: continue
                    for w in a4:
                        om = 2 * math.asinh(math.sqrt(u + v + w))
                        x = math.exp(-M3 * om)
                        s += 2 * math.log((1 + x) / (1 - x))
        return s
    return 2 * P(M, M) + P(M, 2 * M)
for n in (2, 3, 5, 6, 7, 9, 12, 16, 24, 32):
    print("  n", n, " Phi_G(4n) = %.6f" % PhiG(n, 4 * n))
