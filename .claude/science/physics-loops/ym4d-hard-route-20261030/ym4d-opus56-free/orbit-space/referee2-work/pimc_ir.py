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
    K = [[max(x, 1e-22) for x in r] for r in K]     # exact values below 1e-20 are lost to rounding; harmless floor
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
    eq = 0.0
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
            eq += 5 * sum((sum(phi[a] for a in st[V * t: V * t + V]) / V) ** 2 for t in range(Nt)) / Nt
        if el > secs:
            break
    return m2 / n, m4 / n, ph2 / n, int(n), eq / n

if __name__ == "__main__":
    import itertools
    print("test of (8.1) summed over k != 0:  <phi^2> - S_M(0)/|X|  <=  (1/2)(s/j)^(1/2) |X|^-1 sum_{k != 0} eps(k)^(-1/2)   (T = 2L, eps = 0.1)")
    for D, L, j, secs in ((2, 4, 0.5, 20), (2, 4, 0.7, 20), (2, 4, 1.0, 20), (2, 6, 0.7, 30), (3, 4, 0.3, 30), (3, 4, 0.42, 40), (3, 4, 0.6, 40)):
        res = [run(D, L, 2.0 * L, 0.1, j, secs / 2, sd) for sd in (1, 2)]
        vals = [r[2] - r[4] for r in res]
        c = [2 * (1 - math.cos(2 * pi * i / L)) for i in range(L)]
        s = sum(sum(k) ** -0.5 for k in itertools.product(c, repeat=D) if sum(k) > 0) / L ** D
        b = 0.5 * j ** -0.5 * s
        print("  D=%d L=%d j=%.2f: left side %.4f / %.4f (two runs)  bound %.4f  ratio %.3f ; <phi^2>=%.4f S(0)/|X|=%.4f" % (D, L, j, vals[0], vals[1], b, sum(vals) / 2 / b, (res[0][2] + res[1][2]) / 2, (res[0][4] + res[1][4]) / 2))
        sys.stdout.flush()
