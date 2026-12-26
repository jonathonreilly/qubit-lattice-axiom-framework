# Referee test of the identity in Theorem 2T on class functions of one SU(2) (3-sphere of radius 2, Ric = 1/2).
# T = exp(-W/2) exp(tau Delta) exp(-W/2) in the basis chi_n = sin(n th)/sin(th), -Delta chi_n = (n^2-1)/4 chi_n.
# Radial calculus: r = 2 th; f_r = f'/2, f_rr = f''/4; Hess f = diag(f_rr, (1/2)cot(th) f_r, (1/2)cot(th) f_r).
import math
pi = math.pi
N = 26          # characters
NQ = 400        # quadrature points in theta (midpoint rule is spectrally accurate here)

def jacobi(A):
    n = len(A)
    A = [r[:] for r in A]
    V = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for sweep in range(60):
        off = sum(A[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        if off < 1e-28:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(A[p][q]) < 1e-300:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * A[p][q])
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    a, b = A[k][p], A[k][q]
                    A[k][p], A[k][q] = c * a - s * b, s * a + c * b
                for k in range(n):
                    a, b = A[p][k], A[q][k]
                    A[p][k], A[q][k] = c * a - s * b, s * a + c * b
                for k in range(n):
                    a, b = V[k][p], V[k][q]
                    V[k][p], V[k][q] = c * a - s * b, s * a + c * b
    return [A[i][i] for i in range(n)], V

ths = [(i + 0.5) * pi / NQ for i in range(NQ)]
wq = [2 / pi * math.sin(t) ** 2 * pi / NQ for t in ths]       # Haar measure on class functions

def chi(n, t):      # chi, chi', chi''
    s, c = math.sin(t), math.cos(t)
    sn, cn = math.sin(n * t), math.cos(n * t)
    f = sn / s
    f1 = (n * cn - f * c) / s
    # chi'' from the eigenvalue equation chi'' + 2 cot chi' = -(n^2-1) chi
    f2 = -(n * n - 1) * f - 2 * c / s * f1
    return f, f1, f2

tab = [[chi(n, t) for t in ths] for n in range(1, N + 1)]

def run(name, W, tau, level):
    e = [math.exp(-0.5 * W(t)) for t in ths]
    M = [[sum(wq[i] * tab[a][i][0] * tab[b][i][0] * e[i] for i in range(NQ)) for b in range(N)] for a in range(N)]
    heat = [math.exp(-tau * (n * n - 1) / 4) for n in range(1, N + 1)]
    T = [[sum(M[a][k] * heat[k] * M[k][b] for k in range(N)) for b in range(N)] for a in range(N)]
    ev, V = jacobi(T)
    order = sorted(range(N), key=lambda i: -ev[i])
    L0, L1 = ev[order[0]], ev[order[level]]
    vac = [V[k][order[0]] for k in range(N)]
    exc = [V[k][order[level]] for k in range(N)]
    aE = -math.log(L1 / L0)
    # Psi = e^{-W/2} Phi ;  Psi f = e^{-W/2} (Phi f)
    psi = [sum(M[a][k] * vac[k] for k in range(N)) for a in range(N)]
    pf = [sum(M[a][k] * exc[k] for k in range(N)) for a in range(N)]

    def fields(coef, sig):
        c = [coef[n - 1] * math.exp(-sig * (n * n - 1) / 4) for n in range(1, N + 1)]
        return [[sum(c[a] * tab[a][i][d] for a in range(N)) for i in range(NQ)] for d in range(3)]

    def at(sig):
        P = fields(psi, sig)
        Q = fields(pf, sig)
        R = fields(psi, tau - sig)
        lhs = rhs = F = G = tot = 0.0
        for i in range(NQ):
            p, p1, p2 = P[0][i], P[1][i], P[2][i]
            q, q1, q2 = Q[0][i], Q[1][i], Q[2][i]
            f = q / p
            f1 = (q1 - f * p1) / p
            f2 = (q2 - 2 * f1 * p1 - f * p2) / p
            l2 = p2 / p - (p1 / p) ** 2                 # (log Psi)''
            nu = wq[i] * p * R[0][i] / L0
            cot = math.cos(ths[i]) / math.sin(ths[i])
            hess2 = (f2 / 4) ** 2 + 2 * (cot * f1 / 4) ** 2
            g2 = f1 * f1 / 4
            lhs += nu * 2 * (l2 / 4) * g2
            rhs += nu * (hess2 + 0.5 * g2)
            F += nu * g2
            G += nu * f * f
            tot += nu
        return lhs, rhs, F, G, tot
    ns = 160
    h = tau / ns
    vals = [at(k * h) for k in range(ns + 1)]
    simp = lambda j: h / 3 * sum(vals[k][j] * (1 if k in (0, ns) else 4 if k % 2 else 2) for k in range(ns + 1))
    LHS = simp(0)
    RHS = simp(1) - 0.5 * (1 - math.exp(-2 * aE)) * vals[0][2]
    meanR = sum((vals[k][2] / vals[k][3]) * (1 if k in (0, ns) else 4 if k % 2 else 2) for k in range(ns + 1)) * h / 3 / tau
    print("%-34s level %d aE=%.6f | nu mass %.10f..%.10f | LHS %.10f RHS %.10f diff %.1e | F(tau)/F(0) %.8f exp(-2aE) %.8f | mean F/G %.8f aE/tau %.8f"
          % (name, level, aE, min(v[4] for v in vals), max(v[4] for v in vals), LHS, RHS, LHS - RHS, vals[-1][2] / vals[0][2], math.exp(-2 * aE), meanR, aE / tau))

def hk(tau):
    def W(t):
        s = sum(n * math.sin(n * t) / math.sin(t) * math.exp(-tau * (n * n - 1) / 4) for n in range(1, 60))
        return -math.log(s)
    return W

run("W = -log k_tau, tau = 1", hk(1.0), 1.0, 1)
run("W = -log k_tau, tau = 1", hk(1.0), 1.0, 2)
run("W = -log k_tau, tau = 0.7", hk(0.7), 0.7, 1)
run("W = 2 cos + 0.8 cos^2, tau=0.5", lambda t: 2 * math.cos(t) + 0.8 * math.cos(t) ** 2, 0.5, 1)
