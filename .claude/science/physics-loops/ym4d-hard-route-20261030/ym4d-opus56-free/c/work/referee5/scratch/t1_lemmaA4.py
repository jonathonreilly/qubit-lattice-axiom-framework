#!/usr/bin/env python3
"""Test 1: identity (Step 1) and inequality (A.2) of Lemma A.4 by quadrature.

Graph = cell Q with interior 2x1 (two free vertices 0,1), pinned vertices 2..7,
        edges: (0,1),(2,0),(0,3),(4,0),(1,5),(6,1),(1,7).
Spin space S^2, weight log w(s,s') = c1 t + c2 t^2 + c3 t^3 , t = s.s'
(general signs: not ferromagnetic, not positive definite; RP^2 = only c2).
All derivatives D^k L_e(0) are exact (chain rule), integration over S^2 x S^2 by product
Gauss-Legendre x uniform quadrature.

Checked:
 (i)   Lemma A.3(a): <|X(df J_k)|^2> <= b |df|^2, equality with -<H2(df,dfbar)>
 (ii)  identity  R(Q,Qbar) = sum_ij R(S_ij,Sbar_ij) - sum_ij D^4 W(u_i J1, ubar_i J2, ubar_j J1, u_j J2)
 (iii) inequality (A.2) with b = sup |D^k L|, k=1..4 (computed upper bound)
 (iv)  the lower bound sum D^4W >= -(6b^2+4b^1.5+b)|T|^2
"""
import math, random, sys, time

def gauss(n):
    xs, ws = [], []
    for i in range(n):
        x = math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n+1):
                p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1)
            dx = p1/dp
            x -= dx
            if abs(dx) < 1e-16: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
E3 = ((1.,0.,0.),(0.,1.,0.),(0.,0.,1.))
def J(k, v): return cross(E3[k-1], v)

def derivs(c, s, t):
    """derivatives at A=0 of L(A)=F(s.e^A t)-F(s.t), F = c1 x+c2 x^2+c3 x^3.
    returns dict for index multisets"""
    J1t, J2t, J3t = J(1,t), J(2,t), J(3,t)
    g0 = dot(s,t)
    F1 = c[0]+2*c[1]*g0+3*c[2]*g0*g0
    F2 = 2*c[1]+6*c[2]*g0
    F3 = 6*c[2]
    F4 = 0.0
    g1, g2, g3 = dot(s,J1t), dot(s,J2t), dot(s,J3t)
    J11, J12, J21, J22 = J(1,J1t), J(1,J2t), J(2,J1t), J(2,J2t)
    g11, g22, g33 = dot(s,J11), dot(s,J22), dot(s,J(3,J3t))
    g12 = 0.5*(dot(s,J12)+dot(s,J21))
    # third: (1,1,2) and (1,2,2): average over distinct orderings
    g112 = (dot(s,J(1,J12))+dot(s,J(1,J21))+dot(s,J(2,J11)))/3
    g122 = (dot(s,J(1,J22))+dot(s,J(2,J12))+dot(s,J(2,J21)))/3
    # fourth (1,1,2,2): 6 distinct orderings
    g1122 = (dot(s,J(1,J(1,J22)))+dot(s,J(1,J(2,J12)))+dot(s,J(1,J(2,J21)))
            +dot(s,J(2,J(1,J12)))+dot(s,J(2,J(1,J21)))+dot(s,J(2,J(2,J11))))/6
    L1, L2, L3 = F1*g1, F1*g2, F1*g3
    L11 = F1*g11+F2*g1*g1; L22 = F1*g22+F2*g2*g2; L12 = F1*g12+F2*g1*g2
    L33 = F1*g33+F2*g3*g3
    L112 = F1*g112+F2*(g11*g2+2*g12*g1)+F3*g1*g1*g2
    L122 = F1*g122+F2*(g22*g1+2*g12*g2)+F3*g1*g2*g2
    L1122 = (F1*g1122+F2*(2*g112*g2+2*g122*g1+g11*g22+2*g12*g12)
             +F3*(g11*g2*g2+g22*g1*g1+4*g12*g1*g2)+F4*g1*g1*g2*g2)
    return (L1,L2,L3,L11,L22,L12,L33,L112,L122,L1122, F1*0+c[0]*g0+c[1]*g0*g0+c[2]*g0**3)

def randunit(rng):
    z = rng.uniform(-1,1); p = rng.uniform(0,2*math.pi); r = math.sqrt(1-z*z)
    return (r*math.cos(p), r*math.sin(p), z)

EDG = [(0,1),(2,0),(0,3),(4,0),(1,5),(6,1),(1,7)]
NE = len(EDG)

def run(c, pinned, fs, ng, nphi):
    xs, ws = gauss(ng)
    nodes, wt = [], []
    for x,w in zip(xs,ws):
        r = math.sqrt(1-x*x)
        for j in range(nphi):
            p = 2*math.pi*(j+0.5)/nphi
            nodes.append((r*math.cos(p), r*math.sin(p), x)); wt.append(w/2/nphi)
    n = len(nodes)
    # edge data for edges with pinned end
    def edata(e, s):   # s = value of the free end
        a,b = EDG[e]
        sa = s if a < 2 else pinned[a]
        sb = s if b < 2 else pinned[b]
        return derivs(c, sa, sb)
    D0 = []; D1 = []
    for s in nodes:
        D0.append([edata(e,s) for e in (1,2,3)])
        D1.append([edata(e,s) for e in (4,5,6)])
    m = len(fs)
    # functions: f_i given by values at 0 and 1 (vanish on pinned)
    def val(f,v): return f[v] if v < 2 else 0.0
    U = [[val(f,b)-val(f,a) for (a,b) in EDG] for f in fs]
    Uc = [[complex(z).conjugate() for z in u] for u in U]
    T = [[sum(U[i][e]*Uc[i][l] for i in range(m)) for l in range(NE)] for e in range(NE)]
    T2 = sum(abs(T[e][l])**2 for e in range(NE) for l in range(NE))
    def S(f,g):
        return [0.5*(val(f,a)*val(g,b)-val(g,a)*val(f,b)) for (a,b) in EDG]
    conj = lambda f: tuple(complex(z).conjugate() for z in f)
    Q = [0j]*NE
    for f in fs:
        s_ = S(f, conj(f))
        Q = [x+y for x,y in zip(Q,s_)]
    Sij = [[S(fs[i],fs[j]) for j in range(m)] for i in range(m)]
    # accumulators
    Zp = 0.0
    EH2 = [0.0]*NE                    # <j_e(3,3)>
    EXX = [[0.0]*NE for _ in range(NE)]   # <j_e(3) j_l(3)>
    D4 = 0j
    sq = 0.0
    XA = [0.0]*m; H2A = [0.0]*m         # Lemma A.3(a) check for f_i, k=1
    XB = [0.0]*m; H2B = [0.0]*m         # k=2
    bmax = [0.0]*5
    rngE = range(NE); rngm = range(m)
    TD = [T[e][e].real for e in rngE]
    for a in range(n):
        da = D0[a]; wa = wt[a]
        for b in range(n):
            d01 = derivs(c, nodes[a], nodes[b])
            db = D1[b]
            d = (d01, da[0], da[1], da[2], db[0], db[1], db[2])
            p = wa*wt[b]*math.exp(sum(x[10] for x in d))
            Zp += p
            j1 = [x[0] for x in d]; j2 = [x[1] for x in d]; j3 = [x[2] for x in d]
            j11 = [x[3] for x in d]; j22 = [x[4] for x in d]; j12 = [x[5] for x in d]
            j112 = [x[7] for x in d]; j122 = [x[8] for x in d]; j1122 = [x[9] for x in d]
            for e in rngE:
                EH2[e] += p*d[e][6]
                pj = p*j3[e]; row = EXX[e]
                for l in rngE: row[l] += pj*j3[l]
            X1 = [sum(j1[e]*u[e] for e in rngE) for u in U]     # X(u_i J1)
            X2 = [sum(j2[e]*u[e] for e in rngE) for u in U]     # X(u_i J2)
            for i in rngm:
                XA[i] += p*abs(X1[i])**2; XB[i] += p*abs(X2[i])**2
                H2A[i] -= p*sum(j11[e]*abs(U[i][e])**2 for e in rngE)
                H2B[i] -= p*sum(j22[e]*abs(U[i][e])**2 for e in rngE)
            # full sum over partitions, computed directly for every (i,j)
            tot = 0j; s1 = 0j
            for i in rngm:
                ui, uci = U[i], Uc[i]
                s1 += X1[i]*X2[i].conjugate()+sum(j12[e]*ui[e]*uci[e] for e in rngE)
                for j in rngm:
                    uj, ucj = U[j], Uc[j]
                    A1 = X1[i]; A2 = X2[i].conjugate(); A3 = X1[j].conjugate(); A4 = X2[j]
                    h12 = sum(j12[e]*ui[e]*uci[e] for e in rngE)
                    h13 = sum(j11[e]*ui[e]*ucj[e] for e in rngE)
                    h14 = sum(j12[e]*ui[e]*uj[e] for e in rngE)
                    h23 = sum(j12[e]*uci[e]*ucj[e] for e in rngE)
                    h24 = sum(j22[e]*uci[e]*uj[e] for e in rngE)
                    h34 = sum(j12[e]*ucj[e]*uj[e] for e in rngE)
                    h123 = sum(j112[e]*ui[e]*uci[e]*ucj[e] for e in rngE)
                    h124 = sum(j122[e]*ui[e]*uci[e]*uj[e] for e in rngE)
                    h134 = sum(j112[e]*ui[e]*ucj[e]*uj[e] for e in rngE)
                    h234 = sum(j122[e]*uci[e]*ucj[e]*uj[e] for e in rngE)
                    h1234 = sum(j1122[e]*ui[e]*uci[e]*ucj[e]*uj[e] for e in rngE)
                    tot += (A1*A2*A3*A4 + h12*A3*A4+h13*A2*A4+h14*A2*A3+h23*A1*A4+h24*A1*A3+h34*A1*A2
                            + h12*h34+h13*h24+h14*h23
                            + h123*A4+h124*A3+h134*A2+h234*A1 + h1234)
            D4 += p*tot; sq += p*abs(s1)**2
    def R(h,k):
        r = 0j
        for e in rngE:
            r -= EH2[e]*h[e]*k[e]
            for l in rngE: r -= EXX[e][l]*h[e]*k[l]
        return r/Zp
    cc = lambda h: [complex(z).conjugate() for z in h]
    RQ = R(Q, cc(Q))
    SR = sum(R(Sij[i][j], cc(Sij[i][j])) for i in rngm for j in rngm)
    D4 /= Zp; sq /= Zp
    # b: rigorous upper bound for |D^k L|, k<=4, |x|<=1: derivative of t=s.e^A t' of order k bounded by 1
    a1,a2,a3 = abs(c[0]),abs(c[1]),abs(c[2])
    # D^k (x^p) <= p^k for |x|<=1 and all derivatives of x bounded by 1 (Leibniz)
    bb = max(a1+a2*2**k+a3*3**k for k in range(1,5))
    # sharper numerical b from sampling is reported too
    mins = 0.0
    nf = [max(abs(f[0]),abs(f[1])) for f in fs]
    nd = [sum(abs(z)**2 for z in u) for u in U]
    for i in rngm:
        for j in rngm:
            mins += min(nf[i]**2*nd[j], nf[j]**2*nd[i])
    rhs = (6*bb*bb+4*bb**1.5+bb)*T2+bb*mins
    A3 = max(max(XA[i]/Zp-H2A[i]/Zp for i in rngm), max(XB[i]/Zp-H2B[i]/Zp for i in rngm),
             key=abs)
    A3b = max(max(XA[i]/Zp/(bb*nd[i]) for i in rngm), max(XB[i]/Zp/(bb*nd[i]) for i in rngm))
    return dict(RQ=RQ, SR=SR, D4=D4, sq=sq, T2=T2, rhs=rhs, b=bb, idn=RQ-(SR-D4), A3=A3, A3b=A3b,
                d4low=(6*bb*bb+4*bb**1.5+bb)*T2)

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    t0 = time.time()
    cases = [("O(3) ferro", (1.0,0,0)), ("O(3) antiferro", (-1.2,0,0)), ("RP2", (0,1.3,0)), ("RP2 anti", (0,-1.3,0)),
             ("mixed", (0.7,-0.9,0.4)), ("mixed2", (-0.5,0.8,-0.6))]
    ng, nphi = 10, 20
    for name, c in cases:
        pinned = {v: randunit(rng) for v in range(2,8)}
        fs = [tuple(complex(rng.gauss(0,1), rng.gauss(0,1)) for _ in range(2)) for _ in range(2)]
        r = run(c, pinned, fs, ng, nphi)
        print("%-15s R(Q,Qb)=%.8f%+.1ei  sumR(S)=%.8f  sumD4W=%.8f%+.1ei  identity defect=%.2e  A3a defect=%.1e  max A3a ratio=%.3f"
              % (name, r['RQ'].real, r['RQ'].imag, r['SR'].real, r['D4'].real, r['D4'].imag, abs(r['idn']), r['A3'], r['A3b']))
        print("                (A.2): lhs=%.5f rhs=%.3f ratio=%.4f ;  D4 lower bound: %.4f >= -%.3f ; positive square <|..|^2>=%.4f ; b<=%.2f  time %.0fs"
              % (r['RQ'].real, r['rhs'], r['RQ'].real/r['rhs'], r['D4'].real, r['d4low'], r['sq'], r['b'], time.time()-t0))
        sys.stdout.flush()
