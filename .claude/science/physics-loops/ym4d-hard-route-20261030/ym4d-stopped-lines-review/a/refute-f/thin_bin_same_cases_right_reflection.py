# Same random cases as the control, mirror image WITH complex conjugation as in D (2069). All pass.
# Toy test of the thin-bin step (S 4164-4171, (262')): 2D Ising transfer matrix on a ring.
# One local field per occupied cell, each at its OWN time inside a bin of width d1.
# Claimed (chessboard, q->infinity):  ||T||/lam_L^d1 <= prod_{occupied} [||T_ref||/lam_2h^d1]^(1/2) * exp(d1*(log lam_2h/2 - log lam_L/n))
# so the volume cost is paid per OCCUPIED cell and is proportional to d1.
import math, random, cmath
random.seed(7)
NOTCONV = 0

def make(L, K, Kp):
    N = 1 << L
    half = [0.0]*N
    for s in range(N):
        e = 0
        for i in range(L):
            a = 1 if (s >> i) & 1 else -1
            b = 1 if (s >> ((i+1) % L)) & 1 else -1
            e += a*b
        half[s] = math.exp(0.5*K*e)
    ep, em = math.exp(Kp), math.exp(-Kp)
    def V(v):
        v = [half[s]*v[s] for s in range(N)]
        for i in range(L):
            b = 1 << i
            for s in range(N):
                if not s & b:
                    x, y = v[s], v[s | b]
                    v[s] = ep*x+em*y
                    v[s | b] = em*x+ep*y
        return [half[s]*v[s] for s in range(N)]
    return N, V

def nrm(v): return math.sqrt(sum(abs(x)**2 for x in v))

def opnorm(N, apply, applyT, it=None, tol=1e-13):
    it = it or (20000 if N <= 256 else 600)
    calm = 0
    v = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(N)]
    n = nrm(v); v = [x/n for x in v]; old = 0
    for _ in range(it):
        w = applyT(apply(v)); n = nrm(w); v = [x/n for x in w]
        calm = calm+1 if abs(n-old) < tol*n else 0
        old = n
        if calm >= 5: break
    else:
        global NOTCONV; NOTCONV += 1
    return math.sqrt(n)

def diag_from_cells(L, h, cells):
    # cells: dict cell index -> table of 2^h complex values (bit j = j-th site of the cell, left to right)
    N = 1 << L; d = [1.0]*N
    for c, tab in cells.items():
        for s in range(N):
            d[s] = d[s]*tab[(s >> (c*h)) & ((1 << h)-1)]
    return d

def mirror(tab, h):
    out = [0]*len(tab)
    for s in range(len(tab)):
        r = 0
        for j in range(h):
            if (s >> j) & 1: r |= 1 << (h-1-j)
        out[r] = tab[s]
    return out

def layer(N, V, diags, d1):
    # T = V D_1 V D_2 ... V   (d1 factors V)
    def ap(v):
        for k in range(d1, 0, -1):
            v = V(v)
            if k > 1 and (k-1) in diags:
                D = diags[k-1]; v = [D[s]*v[s] for s in range(N)]
        return v
    def apT(v):
        for k in range(1, d1+1):
            v = V(v)
            if k < d1 and k in diags:
                D = diags[k]; v = [D[s].conjugate()*v[s] for s in range(N)]
        return v
    return ap, apT

def run(L, h, K, Kp, d1, trials):
    n = L//h
    N, V = make(L, K, Kp); M, W = make(2*h, K, Kp)
    lamL = opnorm(N, V, V); lam2 = opnorm(M, W, W)
    cost = d1*(0.5*math.log(lam2)-math.log(lamL)/n)
    worst = 0
    for _ in range(trials):
        occ = [c for c in range(n) if random.random() < 0.7] or [0]
        tabs = {}; times = {}
        for c in occ:
            # fields sharply different in size and phase
            tabs[c] = [cmath.rect(math.exp(random.gauss(0, 1.2)), random.uniform(0, 2*math.pi)) for _ in range(1 << h)]
            times[c] = random.randint(1, d1-1)
        diags = {k: diag_from_cells(L, h, {c: tabs[c] for c in occ if times[c] == k}) for k in set(times.values())}
        ap, apT = layer(N, V, diags, d1)
        lhs = math.log(opnorm(N, ap, apT))-d1*math.log(lamL)
        rhs = 0
        for c in occ:
            D = diag_from_cells(2*h, h, {0: tabs[c], 1: [z.conjugate() for z in mirror(tabs[c], h)]})
            a2, a2T = layer(M, W, {times[c]: D}, d1)
            rhs += 0.5*(math.log(opnorm(M, a2, a2T))-d1*math.log(lam2)) + cost
        worst = max(worst, math.exp(lhs-rhs)) if worst else math.exp(lhs-rhs)
    return cost, worst


for (L, h, K, Kp) in ((8, 2, 0.44, 0.44), (8, 2, 0.2, 0.9), (12, 3, 0.44, 0.44), (12, 2, 0.6, 0.3)):
    # Kp here is the dual-type coupling in the kernel exp(Kp s s'); both couplings >=0
    for d1 in (2, 3, 5):
        tr = 12 if L == 8 else 3
        c, w = run(L, h, K, Kp, d1, tr)
        print("L=%2d h=%d K=%.2f K'=%.2f d1=%d  cost/occupied cell=%.5f  cost/d1=%.5f  max LHS/RHS=%.8f %s  not converged so far: %d"
              % (L, h, K, Kp, d1, c, c/d1, w, "OK" if w <= 1+1e-9 else "VIOLATED", NOTCONV), flush=True)
