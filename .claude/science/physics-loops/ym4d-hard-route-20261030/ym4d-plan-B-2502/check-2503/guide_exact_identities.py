# GUIDE ONLY (floating point). Toy finite models for the exact identities that INPUT uses.
# Nothing here is a proof step. Predeclared expectations are printed with each test.
import numpy as np, itertools, math
rng = np.random.default_rng(2503)

def affinity(p):
    # p[x,y] joint pmf. A(p) = sum sqrt(p(x,y)p(x',y')p(x',y)p(x,y')) = ||sqrt(p)||_4^4 (Schatten)
    K = np.sqrt(p)
    M = K @ K.T
    return float(np.sum(M*M))
def mutual_info(p):
    px = p.sum(1, keepdims=True); py = p.sum(0, keepdims=True)
    m = p > 0
    return float(np.sum(p[m]*np.log(p[m]/(px@py)[m])))

print('TEST 1: (1) and A(p_X)=M(2b)/M(b)^2. Expect G<=D<=2G, G<=I, A=exp(-D) to rounding.')
worst = 0
for trial in range(200):
    n = rng.integers(2, 7)
    S = rng.random((n, n))**rng.integers(1,4)
    T = S @ S.T                      # symmetric, entrywise positive, positive semidefinite
    lam = np.linalg.eigvalsh(T)
    R = T/lam[-1]
    b = 2*rng.integers(1, 5)
    Mb = np.trace(np.linalg.matrix_power(R, b)); M2b = np.trace(np.linalg.matrix_power(R, 2*b))
    G = math.log(Mb); D = 2*G - math.log(M2b)
    K = np.linalg.matrix_power(R, b//2)
    p = K*K/Mb
    assert abs(p.sum()-1) < 1e-10
    A = affinity(p); I = mutual_info(p)
    assert G <= D + 1e-12 <= 2*G + 2e-12
    assert G <= I + 1e-10, (G, I)
    worst = max(worst, abs(A - math.exp(-D)))
print('  200 random transfers: all inequalities held; max |A - exp(-D)| =', worst)

print('TEST 2: (3) slabs on a time circle. Expect I(slab0;slab1) <= G(g0)+G(g1)-G(b).')
def slab_test(n, a0, a1, g0, g1):
    S = rng.random((n, n)); T = S @ S.T; R = T/np.linalg.eigvalsh(T)[-1]
    P = lambda k: np.linalg.matrix_power(R, k)
    b = a0+a1+g0+g1
    # slab i path = (a_i+1) slices. joint weight = prod R over slab0 steps * R^{g0}(y0,x1) * prod R slab1 * R^{g1}(y1,x0)
    paths0 = list(itertools.product(range(n), repeat=a0+1)); paths1 = list(itertools.product(range(n), repeat=a1+1))
    def w(path): 
        v = 1.0
        for s, t in zip(path[:-1], path[1:]): v *= R[s, t]
        return v
    Rg0, Rg1 = P(g0), P(g1)
    J = np.array([[w(p0)*Rg0[p0[-1], p1[0]]*w(p1)*Rg1[p1[-1], p0[0]] for p1 in paths1] for p0 in paths0])
    Mb = np.trace(P(b)); assert abs(J.sum() - Mb) < 1e-9*Mb
    J /= Mb
    I = mutual_info(J)
    bound = math.log(np.trace(Rg0)) + math.log(np.trace(Rg1)) - math.log(Mb)
    return I, bound
bad = 0; tight = 1e9
for trial in range(300):
    n = int(rng.integers(2, 4)); a0, a1 = int(rng.integers(0, 3)), int(rng.integers(0, 3)); g0, g1 = int(2*rng.integers(1, 4)), int(2*rng.integers(1, 4))
    I, bd = slab_test(n, a0, a1, g0, g1)
    bad += I > bd + 1e-10; tight = min(tight, bd - I)
print('  300 random cases, even gaps: violations =', bad, '; smallest slack =', tight)
bad = 0
for trial in range(300):
    n = int(rng.integers(2, 4)); a0, a1 = int(rng.integers(0, 3)), int(rng.integers(0, 3)); g0, g1 = int(rng.integers(1, 6)), int(rng.integers(1, 6))
    I, bd = slab_test(n, a0, a1, g0, g1); bad += I > bd + 1e-10
print('  300 random cases, any positive gaps (PSD transfer): violations =', bad)

print('TEST 3: (27) dropping labels. Expect A(tilde p) <= A(p) <= (r0 r1)^4 A(tilde p).')
worst_ratio = 0; viol = 0
for trial in range(2000):
    nx, ny, r0, r1 = int(rng.integers(1, 4)), int(rng.integers(1, 4)), int(rng.integers(1, 4)), int(rng.integers(1, 4))
    pt = rng.random((nx, r0, ny, r1))**int(rng.integers(1, 12)); pt /= pt.sum()
    At = affinity(pt.reshape(nx*r0, ny*r1)); A = affinity(pt.sum(axis=(1, 3)))
    viol += (At > A + 1e-12) or (A > (r0*r1)**4*At + 1e-12)
    worst_ratio = max(worst_ratio, (A/At)/((r0*r1)**4))
print('  2000 random cases: violations =', viol, '; largest (A/A_tilde)/(r0 r1)^4 =', worst_ratio)
# extremal structure: labels = perfect copies of independent uniform bits -> ratio (r0 r1)... check a designed case
r = 2
pt = np.zeros((1, r, 1, r)); 
for i in range(r): pt[0, i, 0, i] = 1/r          # x,y trivial, labels perfectly correlated
print('  designed case (perfectly correlated labels, r0=r1=2): A_tilde =', affinity(pt.reshape(r, r)), ' A = 1, ratio =', 1/affinity(pt.reshape(r, r)), ' bound =', (r*r)**4)

print('TEST 4: (37) derivative of log affinity under unflagged letter refresh. Expect d/dz log A = E(z) >= 0.')
def refresh(p, axis, nu, z):
    # replace letter on given axis by a nu-draw with prob 1-e^{-z}
    q = np.moveaxis(p, axis, 0)
    marg = q.sum(0, keepdims=True)
    out = math.exp(-z)*q + (1-math.exp(-z))*nu.reshape((-1,)+(1,)*(q.ndim-1))*marg
    return np.moveaxis(out, 0, axis)
def law_z(p, nus, z):
    for ax, nu in enumerate(nus): p = refresh(p, ax, nu, z)
    return p
def logA_and_E(p, nus, nxaxes, z):
    pz = law_z(p, nus, z)
    shp = pz.shape; dx = int(np.prod(shp[:nxaxes])); dy = int(np.prod(shp[nxaxes:]))
    P2 = pz.reshape(dx, dy)
    A = affinity(P2)
    # four lists s=(x,x',y,y') with letters; F = p(x,y)p(x',y'), G = p(x',y)p(x,y')
    F = np.einsum('ab,cd->acbd', P2, P2); Gm = np.einsum('cb,ad->acbd', P2, P2)
    Wt = np.sqrt(F*Gm)/A; h = 0.5*np.log(F/Gm)
    full = shp[:nxaxes]+shp[:nxaxes]+shp[nxaxes:]+shp[nxaxes:]
    Wt = Wt.reshape(full); h = h.reshape(full)
    nus4 = list(nus[:nxaxes])+list(nus[:nxaxes])+list(nus[nxaxes:])+list(nus[nxaxes:])
    E = 0.0
    for ax, nu in enumerate(nus4):
        hm = np.moveaxis(h, ax, 0); wm = np.moveaxis(Wt, ax, 0)
        for v, pv in enumerate(nu):
            E += pv*np.sum(wm*(np.cosh(hm[v][None, ...] - hm) - 1))
    return math.log(A), E
maxerr = 0
for trial in range(40):
    shp = (2, 3, 2, 2); nxaxes = 2
    p = rng.random(shp)**3; p /= p.sum()
    nus = [rng.random(k)+0.2 for k in shp]; nus = [v/v.sum() for v in nus]
    z = float(rng.random()*1.5+0.05); dz = 1e-5
    l1, _ = logA_and_E(p, nus, nxaxes, z-dz); l2, _ = logA_and_E(p, nus, nxaxes, z+dz); _, E = logA_and_E(p, nus, nxaxes, z)
    maxerr = max(maxerr, abs((l2-l1)/(2*dz) - E)); assert E >= -1e-12
    lbig, _ = logA_and_E(p, nus, nxaxes, 40.0); assert abs(lbig) < 1e-9
print('  40 random cases: max |finite difference - E(z)| =', maxerr, '; log A(infinity)=0 held')

print('TEST 5: (47) error of the matching test. Expect e = (1/2)e^{-D}E_W e^{-|h|}, e^{-D}/(8 e k) <= e <= e^{-D}/2.')
viol = 0; mn = 1e9
for trial in range(3000):
    nx, ny = int(rng.integers(2, 6)), int(rng.integers(2, 6))
    p = rng.random((nx, ny))**int(rng.integers(1, 30)); p /= p.sum()
    F = np.einsum('ab,cd->acbd', p, p); Gm = np.einsum('cb,ad->acbd', p, p)
    e = 0.5*np.minimum(F, Gm).sum(); A = np.sqrt(F*Gm).sum(); D = -math.log(A)
    m = (F > 0) & (Gm > 0)
    e2 = 0.5*np.sum(np.sqrt(F*Gm)[m]*np.exp(-np.abs(0.5*np.log(F[m]/Gm[m]))))
    assert abs(e - e2) < 1e-12
    k = math.ceil(2*(D+math.log(4)))+1
    lo = math.exp(-D)/(8*math.e*k); hi = math.exp(-D)/2
    viol += not (lo <= e + 1e-15 and e <= hi + 1e-15); mn = min(mn, e/lo)
print('  3000 random cases: violations =', viol, '; smallest e/lower bound =', mn)

print('TEST 6: Bessel inputs of (24). Expect I_{l+1}(z)/I_1(z) increasing in z; scalar ratio m0(beta/2)/m0(beta) bounded (-> 2^{3/2}).')
from scipy.special import ive
ok = True; mx = 0
for beta in [2, 3, 5, 10, 30, 100, 1000, 1e4]:
    for l in range(0, 60):
        # ive = I*exp(-z): ratios are scale free
        r_half = ive(l+1, beta/2)/ive(1, beta/2); r_full = ive(l+1, beta)/ive(1, beta)
        ok &= r_half <= r_full*(1+1e-12)
    m0 = lambda z: 2*ive(1, z)/z           # 2 e^{-z} I_1(z)/z
    mx = max(mx, m0(beta/2)/m0(beta))
    print('   beta=%g  scalar ratio m0(beta/2)/m0(beta) = %.6f' % (beta, m0(beta/2)/m0(beta)))
print('  monotone in beta for l<60 at the listed beta:', ok, '; 2^{3/2} =', 2**1.5)
