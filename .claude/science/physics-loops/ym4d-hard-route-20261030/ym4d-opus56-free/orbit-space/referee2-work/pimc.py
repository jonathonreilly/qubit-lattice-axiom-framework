# Referee simulation (guide only): critical coupling of h (s = 1) for D = 2, 3 from Binder ratios, to test 1.169/D <= kappa_D <= (I_D/0.6449)^2.
# Path integral on X_L x {1..Nt}; time kernel = exact Dirichlet heat kernel of (1/2) d^2 on [-pi/2,pi/2] on a sine grid with Q points
# (no wall discretisation error), potential split off symmetrically (error O(eps^2)).
# Updates: Metropolis on the grid + Wolff clusters for phi -> -phi.
import math, random, sys, time
pi = math.pi

def setup(Q, eps):
    th = [(i + 1) * pi / (Q + 1) for i in range(Q)]
    phi = [t - pi / 2 for t in th]
    K = [[0.0] * Q for _ in range(Q)]
    for a in range(Q):
        for b in range(Q):
            K[a][b] = 2 / (Q + 1) * sum(math.sin(n * th[a]) * math.sin(n * th[b]) * math.exp(-0.5 * eps * n * n) for n in range(1, Q + 1))
    assert min(min(r) for r in K) > 0
    return phi, K

def run(D, L, T, eps, j, secs, seed, Q=32):
    rnd = random.Random(seed)
    R = rnd.random
    phi, K = setup(Q, eps)
    Nt = int(round(T / eps))
    V = L ** D
    N = V * Nt
    # neighbours in space, index = x + V*t
    nb = []
    for x in range(V):
        c = [(x // L ** i) % L for i in range(D)]
        l = []
        for i in range(D):
            for s in (1, -1):
                d = c[:]
                d[i] = (d[i] + s) % L
                l.append(sum(d[k] * L ** k for k in range(D)))
        nb.append(l)
    st = [rnd.randrange(Q) for _ in range(N)]
    # start from an ordered or random configuration depending on the seed
    if seed % 2:
        st = [Q // 2 + 3] * N
    ej = eps * j
    exp = math.exp
    # cluster bond probabilities
    pt = [[max(0.0, 1 - K[a][Q - 1 - b] / K[a][b]) for b in range(Q)] for a in range(Q)]
    ps = [[(1 - exp(-2 * ej * phi[a] * phi[b])) if phi[a] * phi[b] > 0 else 0.0 for b in range(Q)] for a in range(Q)]
    m2 = m4 = n = 0.0
    ph2 = 0.0
    bins = []
    t0 = time.time()
    sweep = 0
    therm = None
    w = 9
    while True:
        # Metropolis
        for t in range(Nt):
            up = V * ((t + 1) % Nt)
            dn = V * ((t - 1) % Nt)
            b0 = V * t
            for x in range(V):
                i = b0 + x
                a = st[i]
                c = a + int((2 * w + 1) * R()) - w
                if c < 0 or c >= Q or c == a:
                    continue
                S = 0.0
                for y in nb[x]:
                    S += phi[st[b0 + y]]
                ku = K[st[up + x]]
                kd = K[st[dn + x]]
                r = ku[c] * kd[c] / (ku[a] * kd[a]) * exp(ej * S * (phi[c] - phi[a]))
                if r >= 1 or R() < r:
                    st[i] = c
        # Wolff clusters: flip total of about one lattice
        for _ in range(3):
            i0 = int(R() * N)
            inc = {i0}
            stack = [i0]
            while stack:
                i = stack.pop()
                a = st[i]
                t, x = divmod(i, V)
                pa = pt[a]
                for k in (V * ((t + 1) % Nt) + x, V * ((t - 1) % Nt) + x):
                    if k not in inc and R() < pa[st[k]]:
                        inc.add(k)
                        stack.append(k)
                pb = ps[a]
                b0 = V * t
                for y in nb[x]:
                    k = b0 + y
                    if k not in inc and R() < pb[st[k]]:
                        inc.add(k)
                        stack.append(k)
            for i in inc:
                st[i] = Q - 1 - st[i]
        sweep += 1
        el = time.time() - t0
        if therm is None:
            if el > 0.15 * secs:
                therm = sweep
            continue
        m = sum(phi[a] for a in st) / N
        m2 += m * m
        m4 += m ** 4
        n += 1
        if sweep % 5 == 0:
            ph2 += sum(phi[a] ** 2 for a in st) / N * 5
        if el > secs:
            break
    return m2 / n, m4 / n, ph2 / n, int(n)

if __name__ == "__main__":
    D = int(sys.argv[1])
    Ls = [int(x) for x in sys.argv[2].split(",")]
    js = [float(x) for x in sys.argv[3].split(",")]
    secs = float(sys.argv[4])
    eps = float(sys.argv[5]) if len(sys.argv) > 5 else 0.2
    asp = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    print("D=%d eps=%.2f T=%.1f*L, %.0f s per point; Q=<M^2>^2/<M^4> (1/3 disordered, 1 ordered); L^D T <M^2> = susceptibility" % (D, eps, asp, secs))
    for j in js:
        out = []
        for L in Ls:
            res = [run(D, L, asp * L, eps, j, secs / 2, sd) for sd in (1, 2)]
            q = [r[0] ** 2 / r[1] for r in res]
            out.append("L=%d: Q=%.4f/%.4f chi=%.3f/%.3f <phi^2>=%.4f (n=%d)" % (L, q[0], q[1], res[0][0] * L ** D * asp * L, res[1][0] * L ** D * asp * L, (res[0][2] + res[1][2]) / 2, res[0][3] + res[1][3]))
        print(" j=%.3f  " % j + "  ".join(out))
        sys.stdout.flush()
