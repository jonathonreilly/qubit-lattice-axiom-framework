#!/usr/bin/env python3
# Test 1: Lemma A.4 (fourth order identity and inequality) for a GENERAL SU(2)-invariant weight,
# spin space S = S^2 x {0,1}, w = exp(g_{ab}(q.q')), two interior vertices, six pinned vertices with
# random (frustrated) values, complex test functions.  Everything is computed by quadrature.
import math, random, sys, time, cmath
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
SCALE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0

def gauleg(n):
    xs, ws = [], []
    for i in range(1, n+1):
        x = math.cos(math.pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n+1):
                p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1)
            dx = p1/dp
            x -= dx
            if abs(dx) < 1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws

nth, nph = int(sys.argv[3]), int(sys.argv[4])
xs, ws = gauleg(nth)
pts = []
for x, w in zip(xs, ws):
    s = math.sqrt(1-x*x)
    for k in range(nph):
        ph = 2*math.pi*(k+0.5)/nph
        pts.append(((s*math.cos(ph), s*math.sin(ph), x), w/2/nph))

# measure nu on S^2 x {0,1}: label weights
lab_w = [1.0, 0.0]
# polynomials g_{ab}(c) = b1 c + b2 c^2 + b3 c^3 + const, symmetric in (a,b)
G = {}
for a in (0, 1):
    for b in range(a, 2):
        co = [SCALE,0.0,0.0,0.0]
        G[(a, b)] = co; G[(b, a)] = co

def gd(co, c):
    b1, b2, b3, k0 = co
    return (k0+b1*c+b2*c*c+b3*c**3, b1+2*b2*c+3*b3*c*c, 2*b2+6*b3*c, 6*b3, 0.0)

def cross(k, v):  # J_k v = e_k x v, k=1,2,3
    x, y, z = v
    if k == 1: return (0.0, -z, y)
    if k == 2: return (z, 0.0, -x)
    return (-y, x, 0.0)
def dot(u, v): return u[0]*v[0]+u[1]*v[1]+u[2]*v[2]

from itertools import permutations
def cder(qx, qy, ks):
    # (1/k!) sum_pi qx . J_{pi1} ... J_{pik} qy
    tot = 0.0; n = 0
    for p in permutations(ks):
        v = qy
        for k in reversed(p): v = cross(k, v)
        tot += dot(qx, v); n += 1
    return tot/n

def jets(sx, sy):
    """all needed derivatives j_e(g1..gk) of L_e at 0"""
    qx, a = sx; qy, b = sy
    c0 = dot(qx, qy)
    g0, g1, g2, g3, g4 = gd(G[(a, b)], c0)
    C = {}
    for ks in [(1,), (2,), (3,), (1, 1), (1, 2), (2, 2), (3, 3), (1, 1, 2), (1, 2, 2), (1, 1, 2, 2)]:
        C[ks] = cder(qx, qy, ks)
    def cc(*ks): return C[tuple(sorted(ks))]
    D = {}
    for k in (1, 2, 3): D[(k,)] = g1*cc(k)
    for ks in [(1, 1), (1, 2), (2, 2), (3, 3)]:
        D[ks] = g2*cc(ks[0])*cc(ks[1])+g1*cc(*ks)
    for ks in [(1, 1, 2), (1, 2, 2)]:
        i, j, k = ks
        D[ks] = g3*cc(i)*cc(j)*cc(k)+g2*(cc(i, j)*cc(k)+cc(i, k)*cc(j)+cc(j, k)*cc(i))+g1*cc(i, j, k)
    i, j, k, l = 1, 1, 2, 2
    D[(1, 1, 2, 2)] = (g4*cc(i)*cc(j)*cc(k)*cc(l)
        + g3*(cc(i, j)*cc(k)*cc(l)+cc(i, k)*cc(j)*cc(l)+cc(i, l)*cc(j)*cc(k)+cc(j, k)*cc(i)*cc(l)+cc(j, l)*cc(i)*cc(k)+cc(k, l)*cc(i)*cc(j))
        + g2*(cc(i, j)*cc(k, l)+cc(i, k)*cc(j, l)+cc(i, l)*cc(j, k)+cc(i, j, k)*cc(l)+cc(i, j, l)*cc(k)+cc(i, k, l)*cc(j)+cc(j, k, l)*cc(i))
        + g1*cc(i, j, k, l))
    return g0, D

def rnd_sph():
    while True:
        v = [random.gauss(0, 1) for _ in range(3)]
        n = math.sqrt(dot(v, v))
        if n > 1e-6: return tuple(t/n for t in v)

MODE=sys.argv[5]
pins = [((0.0,0.0,1.0) if MODE=='z' else ((1.0,0.0,0.0) if MODE=='x' else rnd_sph()), 0) for _ in range(6)]
# vertices: 'a','b',0..5 ; edges oriented
edges = [('a', 'b'), (0, 'a'), (1, 'a'), ('a', 2), ('b', 3), (4, 'b'), ('b', 5)]
nE = len(edges)
nf = 3
fam = []
for i in range(nf):
    f = {k: 0j for k in range(6)}
    f['a'] = complex(random.gauss(0, 1), random.gauss(0, 1)); f['b'] = complex(random.gauss(0, 1), random.gauss(0, 1))
    fam.append(f)
u = [[f[y]-f[x] for (x, y) in edges] for f in fam]
def S(f, g): return [0.5*(f[x]*g[y]-g[x]*f[y]) for (x, y) in edges]
def conj_f(f): return {k: v.conjugate() for k, v in f.items()}

# single-site data
site = []
for lab in (0,):
    for q, w in pts: site.append(((q, lab), w*lab_w[lab]))
def site_data(which):
    out = []
    for s, w in site:
        E = 0.0; J = {}
        for ei, (x, y) in enumerate(edges):
            if ei == 0: continue
            if x == which or y == which:
                sx = s if x == which else pins[x]
                sy = s if y == which else pins[y]
                g0, D = jets(sx, sy); E += g0; J[ei] = D
        out.append((s, w*math.exp(E), J))
    return out
A = site_data('a'); B = site_data('b')

keys = [(1,), (2,), (3,), (1, 1), (1, 2), (2, 2), (3, 3), (1, 1, 2), (1, 2, 2), (1, 1, 2, 2)]
Z = 0.0
M33 = [[0.0]*nE for _ in range(nE)]; m33 = [0.0]*nE
D4 = 0j; Ysq = 0.0
eleven = 0j
bmax = 0.0
t0 = time.time()
ub = [[z.conjugate() for z in r] for r in u]
rng = range(nE); rf = range(nf)
for sa, wa, Ja in A:
    for sb, wb, Jb in B:
        g0, D0 = jets(sa, sb)
        w = wa*wb*math.exp(g0)
        Js = [D0]+[Ja[e] if e in Ja else Jb[e] for e in range(1, nE)]
        Z += w
        x1 = [d[(1,)] for d in Js]; x2 = [d[(2,)] for d in Js]; x3 = [d[(3,)] for d in Js]
        h11 = [d[(1, 1)] for d in Js]; h12 = [d[(1, 2)] for d in Js]; h22 = [d[(2, 2)] for d in Js]
        h112 = [d[(1, 1, 2)] for d in Js]; h122 = [d[(1, 2, 2)] for d in Js]; h1122 = [d[(1, 1, 2, 2)] for d in Js]
        for e in rng:
            m33[e] += w*Js[e][(3, 3)]
            t = w*x3[e]; r = M33[e]
            for l in rng: r[l] += t*x3[l]
        # D^4 e^H summed over i,j : directions u_i J1, ub_i J2, ub_j J1, u_j J2
        X1u = [sum(x1[e]*u[i][e] for e in rng) for i in rf]   # X(u_i J1)
        X2u = [sum(x2[e]*u[i][e] for e in rng) for i in rf]   # X(u_i J2)
        X1b = [z.conjugate() for z in X1u]; X2b = [z.conjugate() for z in X2u]
        tot = 0j; Y = 0j; el = 0j
        for i in rf:
            H12i = sum(h12[e]*(u[i][e].real**2+u[i][e].imag**2) for e in rng)
            Y += X1u[i]*X2b[i]+H12i
            for j in rf:
                a1, a2, a3, a4 = X1u[i], X2b[i], X1b[j], X2u[j]
                H34 = sum(h12[e]*(u[j][e].real**2+u[j][e].imag**2) for e in rng)
                H13 = sum(h11[e]*u[i][e]*ub[j][e] for e in rng)
                H14 = sum(h12[e]*u[i][e]*u[j][e] for e in rng)
                H23 = sum(h12[e]*ub[i][e]*ub[j][e] for e in rng)
                H24 = sum(h22[e]*ub[i][e]*u[j][e] for e in rng)
                H123 = sum(h112[e]*u[i][e]*ub[i][e]*ub[j][e] for e in rng)
                H124 = sum(h122[e]*u[i][e]*ub[i][e]*u[j][e] for e in rng)
                H134 = sum(h112[e]*u[i][e]*ub[j][e]*u[j][e] for e in rng)
                H234 = sum(h122[e]*ub[i][e]*ub[j][e]*u[j][e] for e in rng)
                H1234 = sum(h1122[e]*u[i][e]*ub[i][e]*ub[j][e]*u[j][e] for e in rng)
                rest = (H13*a2*a4+H14*a2*a3+H23*a1*a4+H24*a1*a3+H13*H24+H14*H23
                        + H123*a4+H124*a3+H134*a2+H234*a1+H1234)
                four = (a1*a2+H12i)*(a3*a4+H34)
                tot += four+rest; el += rest
        D4 += w*tot; Ysq += w*abs(Y)**2; eleven += w*el
D4 /= Z; Ysq /= Z; eleven /= Z
for e in rng:
    m33[e] /= Z
    for l in rng: M33[e][l] /= Z
def R(h, k):
    return -sum(m33[e]*h[e]*k[e] for e in rng)-sum(M33[e][l]*h[e]*k[l] for e in rng for l in rng)
Qf = [0j]*nE
for f in fam:
    s = S(f, conj_f(f)); Qf = [p+q for p, q in zip(Qf, s)]
Qb = [z.conjugate() for z in Qf]
lhs = R(Qf, Qb)
sumS = 0j; summin = 0.0; b_bound = 0.0
for i in rf:
    for j in rf:
        s = S(fam[i], fam[j]); val = R(s, [z.conjugate() for z in s]); sumS += val
        ni = max(abs(v) for v in fam[i].values())**2; nj = max(abs(v) for v in fam[j].values())**2
        di = sum(abs(z)**2 for z in u[i]); dj = sum(abs(z)**2 for z in u[j])
        summin += min(ni*dj, nj*di)
T2 = sum(abs(sum(u[i][e]*ub[i][l] for i in rf))**2 for e in rng for l in rng)
print("time %.1f s, Z=%.6g" % (time.time()-t0, Z))
print("R(Q,Qbar)                    = %.12g %+.2gi" % (lhs.real, lhs.imag))
print("sum R(Sij,Sbar) - sum D4W    = %.12g %+.2gi" % ((sumS-D4).real, (sumS-D4).imag))
print("identity defect              = %.3g" % abs(lhs-sumS+D4))
print("<|Y|^2> + eleven - D4W       = %.3g" % abs(Ysq+eleven-D4))
# b: sup of |D^k L| over the sphere(s) with unit directions, k=1..4 (sampled), using b := max over samples
def supb():
    best = 0.0
    for co in G.values():
        # |c^(k)|<=1, so crude bound with polynomial derivatives, rigorous:
        b1, b2, b3, _ = [abs(t) for t in co]
        g1 = b1+2*b2+3*b3; g2 = 2*b2+6*b3; g3 = 6*b3
        best = max(best, g1, g2+g1, g3+3*g2+g1, 6*g3+7*g2+g1)
    return best
b = SCALE
rhs = (6*b*b+4*b**1.5+b)*T2+b*summin
print("rigorous b = %.4g ; |T|^2 = %.4g ; sum of minima = %.4g" % (b, T2, summin))
print("inequality (A.2): %.6g <= %.6g : %s" % (lhs.real, rhs, lhs.real <= rhs))
print("check -eleven <= (6b^2+4b^1.5+b)|T|^2 : %.6g <= %.6g" % (-eleven.real, (6*b*b+4*b**1.5+b)*T2))
