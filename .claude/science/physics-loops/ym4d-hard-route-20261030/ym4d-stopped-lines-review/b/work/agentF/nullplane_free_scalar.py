# Independent test of exact null-plane identities of T56 on the free MASSIVE scalar (mass 1),
# improved stress, two-particle states (x, w), m^2 = |w|^2 + 1/(x(1-x)).
# Identities tested: (1646), (2154), (2158), (1883).  All are paired with an output mass test v(m).
# Everything is an explicit integral; nothing is fitted.
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jv, kv

NX, NW, NL, NR = 48, 420, 420, 500
WMAX, LMAX, RMAX = 60.0, 14.0, 7.0


def gl(n, a, b):
    t, c = leggauss(n)
    return 0.5 * (b - a) * t + 0.5 * (b + a), 0.5 * (b - a) * c


def graded(n, b, p=2):
    # nodes on (0,b) concentrated near 0
    t, c = gl(n, 0.0, 1.0)
    return b * t ** p, b * p * t ** (p - 1) * c


xs, cx = gl(NX, 0.0, 1.0)
ws, cw = graded(NW, WMAX, 2)
ls, cl = graded(NL, LMAX, 2)
rs, cr = gl(NR, 0.0, RMAX)

J0 = jv(0, np.outer(ls, ws))
J1 = jv(1, np.outer(ls, ws))
J2 = jv(2, np.outer(ls, ws))


def flat(a, c):
    # smooth radial test, flat at zero and at infinity, with two derivatives
    def g(r):
        r = np.asarray(r, float)
        out = np.zeros_like(r)
        k = (r > 1e-3) & (r < 40)
        out[k] = np.exp(-a / r[k] ** 2 - c * r[k] ** 2)
        return out

    def u1(r):
        return 2 * a / r ** 3 - 2 * c * r

    def u2(r):
        return -6 * a / r ** 4 - 2 * c

    def g1(r):
        return g(r) * u1(np.maximum(r, 1e-3))

    def g2(r):
        q = np.maximum(r, 1e-3)
        return g(r) * (u1(q) ** 2 + u2(q))

    return g, g1, g2


def bessel_moment(order, mpow, f, m):
    # m^mpow * int r K_order(m r) f(r) dr on an array m
    sh = m.shape
    mm = m.ravel()
    K = kv(order, np.outer(mm, rs))
    return (mm ** mpow * (K @ (cr * rs * f(rs)))).reshape(sh)


def run(a, c, a2, c2, av):
    g, g1, g2 = flat(a, c)
    lap = lambda r: g2(r) + g1(r) / np.maximum(r, 1e-9)
    G = lambda r: g2(r) - g1(r) / np.maximum(r, 1e-9)

    # radial b for (1883): g4 = e^{4 i theta} b(r), and the strings b_{j+1} = b_j' + (4-j) b_j / r
    # use b(r) = exp(-a2/r^2 - c2 r^2); derivatives by repeated symbolic polynomials in r, 1/r
    # represent functions as  P(r) * exp(-a2/r^2 - c2 r^2),  P = dict power -> coefficient
    def dP(P):
        out = {}
        for p, q in P.items():
            out[p - 1] = out.get(p - 1, 0) + p * q
            out[p - 3] = out.get(p - 3, 0) + 2 * a2 * q
            out[p + 1] = out.get(p + 1, 0) - 2 * c2 * q
        return out

    def ev(P):
        base = flat(a2, c2)[0]

        def f(r):
            q = np.maximum(np.asarray(r, float), 1e-3)
            return base(r) * sum(v * q ** p for p, v in P.items())

        return f

    Ps = [{0: 1.0}]
    for j in range(4):
        P = dP(Ps[-1])
        for p, q in Ps[-1].items():
            P[p - 1] = P.get(p - 1, 0) + (4 - j) * q
        Ps.append(P)
    b = [ev(P) for P in Ps]

    v = lambda m: np.exp(-av * m ** 2) * m ** 2
    tot = {k: 0.0 for k in ('1646L', '1646R', '2154L', '2154R', '2158L', '2158R', '1883L', '1883R')}
    parts = np.zeros(5)
    for x, wx in zip(xs, cx):
        mu2 = 1.0 / (x * (1 - x))
        m = np.sqrt(ws ** 2 + mu2)
        h = bessel_moment(0, 4, g, m) * 6.0
        z = 1.0 / 3 - 2 * x * (1 - x) + 2.0 / (3 * m ** 2)
        kap = 2 * (0.5 - x) * np.sqrt(x * (1 - x))
        cc = x * (1 - x) * ws ** 2 / m ** 2
        zeta = lambda f: J0 @ (cw * ws * z * f)
        eta = lambda f: J1 @ (cw * ws * (ws / m) * f)
        gam = lambda f: J2 @ (cw * ws * cc * f)
        dz = (2.0 / 3) * kv(0, np.sqrt(mu2) * ls)
        y1 = ls * np.sqrt((1 - x) / x)
        y2 = ls * np.sqrt(x / (1 - x))
        ev_ = lambda f: x * f(y1) + (1 - x) * f(y2)
        od_ = lambda f: x * f(y1) - (1 - x) * f(y2)
        W = wx * cl * 2 * ls
        s = m ** 2
        vm = v(m)
        # (1646)
        tot['1646L'] += 24 * np.sum(W * dz ** 2 * ev_(g))
        tot['1646R'] += np.sum(W * ls ** 2 * dz * zeta(h))
        # common pieces
        A = np.sum(W * ls ** 2 * zeta(s * vm) * zeta(h))
        A2 = np.sum(W * ls ** 2 * zeta(vm) * zeta(s * h))
        B = np.sum(W * ls ** 2 * kap ** 2 * eta(m * vm) * eta(m * h))
        C = np.sum(W * ls ** 2 * gam(vm) * gam(s * h))
        N = np.sum(W * zeta(vm) * zeta(h))
        Rz = np.sum(W * zeta(s * vm) * ev_(g) * dz)
        Rl = np.sum(W * zeta(vm) * ev_(lap) * dz)
        Ri = -2 * np.sum(W * kap * eta(m * vm) * od_(g1) * dz)
        Rc = 2 * np.sum(W * gam(vm) * ev_(G) * dz)
        tot['2154L'] += A - 4.0 / 3 * B + 2.0 / 3 * C
        tot['2154R'] += 24 * (Rz + Ri + Rc)
        tot['2158L'] += 4 * N + A + A2 - 4.0 / 3 * B
        tot['2158R'] += 24 * (Rz + Rl + Ri)
        # (1883): h-reading = g above, b strings
        Gg = 2 * bessel_moment(4, 6, b[0], m)
        Kh = bessel_moment(0, 2, g, m)
        gK = gam(Kh)
        tot['1883L'] += np.sum(W * gam(vm) * ev_(g) * gam(Gg))
        p = np.array([
            np.sum(W * gam(m ** 4 * vm) * ev_(b[0]) * gK),
            -2 * np.sum(W * kap * eta(m ** 3 * vm) * od_(b[1]) * gK),
            3 * np.sum(W * zeta(m ** 2 * vm) * ev_(b[2]) * gK),
            -2 * np.sum(W * kap * eta(m * vm) * od_(b[3]) * gK),
            np.sum(W * gam(vm) * ev_(b[4]) * gK)])
        parts += 2 * p
        tot['1883R'] += 2 * p.sum()
    return tot, parts


if __name__ == '__main__':
    for args in ((0.3, 0.6, 0.4, 0.5, 0.30), (0.1, 1.1, 0.7, 0.35, 0.15), (1.0, 0.4, 0.2, 0.9, 0.5)):
        t, p = run(*args)
        print('params', args)
        for k in ('1646', '2154', '2158', '1883'):
            L, R = t[k + 'L'], t[k + 'R']
            print('  (%s)  left % .10e   right % .10e   rel.diff % .2e' % (k, L, R, (L - R) / max(abs(L), abs(R))))
        print('  (1883) five right-hand terms j=0..4:', ' '.join('% .4e' % q for q in p))
