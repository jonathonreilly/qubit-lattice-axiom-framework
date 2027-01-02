# GUIDE ONLY (floating point). End-to-end tests of INPUT's reading recipes and of the chain behind (23).
# Written by the checker from INPUT's text (sections 7.1, 7.5, 8.1). Nothing here is a proof step.
import numpy as np, math, itertools
rng = np.random.default_rng(25030)

def qmul(a, b):
    a0, av = a[0], a[1:]; b0, bv = b[0], b[1:]
    return np.concatenate(([a0*b0 - av@bv], a0*bv + b0*av + np.cross(av, bv)))
def qinv(a): return np.concatenate(([a[0]], -a[1:]))
def rand_unit(): 
    v = rng.normal(size=4); return v/np.linalg.norm(v)
def word(*qs):
    out = np.array([1.0, 0, 0, 0])
    for q in qs: out = qmul(out, q)
    return out
def comm_reading(U, V):            # the measured number (21), halved: (1/2)[1 - phi(U V U^-1 V^-1)]
    return 0.5*(1 - word(U, V, qinv(U), qinv(V))[0])
def Ad(u):                         # rotation matrix of conjugation by unit quaternion u
    return np.array([word(u, np.concatenate(([0.0], e)), qinv(u))[1:] for e in np.eye(3)]).T

print('TEST A: section 7.5 recipe. Expect the framed link rotation to be recovered from commutator readings only,')
print('        and to be unchanged when any link or square lift changes sign.')
def chi(W, A, B):                  # subroutine: chi(W) = phi(W)^2 from four commutator readings
    best = None
    for V in (A, B):
        c1 = comm_reading(W, V); c2 = comm_reading(word(W, W), V)
        if best is None or c1 > best[0]: best = (c1, c2)
    return 1.0 if best[0] < 1e-14 else best[1]/(4*best[0])
def frame_data(A, B):
    # returns (a0, b0, a.b) using only chi readings, with the positive-scalar convention for A and B
    a0 = math.sqrt(chi(A, A, B)); b0 = math.sqrt(chi(B, A, B))
    adotb = (chi(word(qinv(A), B), A, B) - chi(word(A, B), A, B))/(4*a0*b0)
    return a0, b0, adotb
def coords_of_C(A, B, C):
    # coordinates (c.a, c.b, c.(a x b)) of Im C (positive-scalar lift) from chi readings only
    a0, b0, adotb = frame_data(A, B)
    c0 = math.sqrt(chi(C, A, B))
    def dot(D, E, d0, e0): return (chi(word(qinv(D), E), A, B) - chi(word(D, E), A, B))/(4*d0*e0)
    ca = dot(A, C, a0, c0); cb = dot(B, C, b0, c0)
    ab0 = a0*b0 - adotb                                   # signed phi(AB) for the product of positive lifts
    cab = dot(word(A, B), C, ab0, c0)                     # Im(AB).Im C ; note chi readings do not see the lift of AB
    return a0, b0, adotb, ca, cb, cab - a0*cb - b0*ca
def gs_frame(asq, bsq, adotb):
    # coordinates of vectors in the orthonormal frame e1 = a/|a|, e2 = (b - (b.e1)e1)/|..|, e3 = e1 x e2
    na = math.sqrt(asq); b1 = adotb/na; b2 = math.sqrt(max(bsq - b1*b1, 0)); return na, b1, b2
def vec_in_frame(a0, b0, adotb, ca, cb, cn):
    asq, bsq = 1 - a0*a0, 1 - b0*b0
    na, b1, b2 = gs_frame(asq, bsq, adotb)
    x = ca/na; y = (cb - b1*x)/b2; z = cn/(na*b2)       # a x b = na*b2 * e3
    return np.array([x, y, z])
def recover_link(A, B, A2t, B2t, A2, B2):
    # A,B: squares at v. A2t,B2t: the squares at v' transported back to v. A2,B2: the squares at v' (read at v').
    va = vec_in_frame(*coords_of_C(A, B, A2t)); vb = vec_in_frame(*coords_of_C(A, B, B2t))
    a0, b0, adotb = frame_data(A2, B2)
    na, b1, b2 = gs_frame(1 - a0*a0, 1 - b0*b0, adotb)
    wa = np.array([na, 0, 0]); wb = np.array([b1, b2, 0])           # a', b' in the frame at v'
    M1 = np.column_stack([va, vb, np.cross(va, vb)]); M2 = np.column_stack([wa, wb, np.cross(wa, wb)])
    return M1 @ np.linalg.inv(M2)
def true_framed(A, B, U, A2, B2):
    def F(A, B):
        a = A[1:]*np.sign(A[0]); b = B[1:]*np.sign(B[0])
        e1 = a/np.linalg.norm(a); e2 = b - (b@e1)*e1; e2 /= np.linalg.norm(e2); return np.column_stack([e1, e2, np.cross(e1, e2)])
    return F(A, B).T @ Ad(U) @ F(A2, B2)
worst = 0; worst_sign = 0
for trial in range(300):
    A, B, A2, B2, U = rand_unit(), rand_unit(), rand_unit(), rand_unit(), rand_unit()
    R1 = recover_link(A, B, word(U, A2, qinv(U)), word(U, B2, qinv(U)), A2, B2)
    worst = max(worst, np.abs(R1 - true_framed(A, B, U, A2, B2)).max())
    s = rng.choice([-1, 1], size=5)
    A_, B_, A2_, B2_, U_ = s[0]*A, s[1]*B, s[2]*A2, s[3]*B2, s[4]*U
    R2 = recover_link(A_, B_, word(U_, A2_, qinv(U_)), word(U_, B2_, qinv(U_)), A2_, B2_)
    worst_sign = max(worst_sign, np.abs(R1 - R2).max())
    assert abs(np.linalg.det(R1) - 1) < 1e-6
print('  300 Haar trials: max |recovered - true framed rotation| = %.2e ; max change under sign flips = %.2e' % (worst, worst_sign))

print('TEST B: section 8.1. Expect: average over the two orders in each product of q_beta(A C^s, B D^t) = q(a+s c, b+t d) + O(1/beta);')
print('        and the polarization (32) recovers (a x b).(c x d) to O(1/beta).')
def small(x, beta): 
    v = x/math.sqrt(beta); return np.concatenate(([math.sqrt(1 - v@v)], v))
def q(u, v): return float(np.cross(u, v)@np.cross(u, v))
def qbeta(U, V, beta): return beta*beta*comm_reading(U, V)
for beta in [1e2, 1e3, 1e4, 1e5]:
    errs = []; errp = []
    for trial in range(50):
        a, b, c, d = [rng.normal(size=3) for _ in range(4)]
        A, B, C, D = [small(x, beta) for x in (a, b, c, d)]
        def avg(P, Qm, s, t):
            Ps = Qm if s > 0 else qinv(Qm)
            return Ps
        def obs(A_, C_, s, B_, D_, t):
            Cs = C_ if s > 0 else qinv(C_); Dt = D_ if t > 0 else qinv(D_)
            vals = [qbeta(w1, w2, beta) for w1 in (word(A_, Cs), word(Cs, A_)) for w2 in (word(B_, Dt), word(Dt, B_))]
            return sum(vals)/4
        S1 = 0; S2 = 0
        for s in (1, -1):
            for t in (1, -1):
                o1 = obs(A, C, s, B, D, t); errs.append(abs(o1 - q(a + s*c, b + t*d)))
                S1 += s*t*o1; S2 += s*t*obs(A, D, s, B, C, t)
        errp.append(abs((S1 - S2)/24 - float(np.cross(a, b)@np.cross(c, d))))
    print('   beta=%g : max |obs - q| = %.3e (times beta: %.2f) ; max polarization error = %.3e (times beta: %.2f)' % (beta, max(errs), max(errs)*beta, max(errp), max(errp)*beta))

print('TEST C: chain behind (23) on finite toy transfers (n states, strips of radius w on a circle of b steps).')
print('        Expect: A(p_S) <= exp(-D(b)); |A(p_S) - exp(-D(b))| <= 2 sqrt(2 ||f - f\'||_1);')
print('        ||f - f\'||_1 <= 2 sqrt(M(b-4w) - M(b)) sqrt(M(b-4w)) / M(b); squared L2 difference of a gap factor = M(b-4w) - M(b).')
def affinity(p):
    K = np.sqrt(p); Mx = K @ K.T; return float(np.sum(Mx*Mx))
for (n, w, b) in [(2, 1, 8), (2, 1, 12), (2, 1, 20), (3, 1, 8), (3, 1, 16), (2, 2, 12), (2, 2, 24)]:
    S = rng.random((n, n)) + 0.3*np.eye(n); T = S @ S.T
    lam, vecs = np.linalg.eigh(T); R = T/lam[-1]; v = np.abs(vecs[:, -1])
    P = lambda k: np.linalg.matrix_power(R, k)
    M = lambda k: float(np.trace(P(k)))
    g = b//2 - 2*w
    paths = list(itertools.product(range(n), repeat=2*w + 1))
    def wpath(p): 
        out = 1.0
        for s, t in zip(p[:-1], p[1:]): out *= R[s, t]
        return out
    Rg = P(g)
    J = np.array([[wpath(p0)*Rg[p0[-1], p1[0]]*wpath(p1)*Rg[p1[-1], p0[0]] for p1 in paths] for p0 in paths])
    assert abs(J.sum() - M(b)) < 1e-9*M(b); J /= M(b)
    A_S = affinity(J); eD = M(2*b)/M(b)**2
    # reference: stationary Doob path law Q on each strip, densities f (true) and f' (central rows with appended bridges)
    Qp = np.array([wpath(p)*v[p[0]]*v[p[-1]] for p in paths]); assert abs(Qp.sum() - 1) < 1e-9
    Kg = Rg/np.outer(v, v); Kh = P(b//2)/np.outer(v, v)
    f = np.array([[Kg[p0[-1], p1[0]]*Kg[p1[-1], p0[0]] for p1 in paths] for p0 in paths])/M(b)
    fp = np.array([[Kh[p0[w], p1[w]]*Kh[p1[w], p0[w]] for p1 in paths] for p0 in paths])/M(b)
    QQ = np.outer(Qp, Qp)
    l1 = float(np.sum(np.abs(f - fp)*QQ))
    ph1 = np.array([[Kg[p0[-1], p1[0]] for p1 in paths] for p0 in paths]); ph1p = np.array([[Kh[p0[w], p1[w]] for p1 in paths] for p0 in paths])
    l2sq = float(np.sum((ph1 - ph1p)**2*QQ))
    ok = (A_S <= eD + 1e-12) and (abs(A_S - eD) <= 2*math.sqrt(2*l1) + 1e-12) and (l1 <= 2*math.sqrt(max(M(b - 4*w) - M(b), 0))*math.sqrt(M(b - 4*w))/M(b) + 1e-12)
    print('   n=%d w=%d b=%2d : A(p_S)=%.6f  exp(-D)=%.6f  ||f-f\'||_1=%.2e  L2^2=%.6e  M(b-4w)-M(b)=%.6e  all three bounds hold: %s' % (n, w, b, A_S, eD, l1, l2sq, M(b - 4*w) - M(b), ok))
