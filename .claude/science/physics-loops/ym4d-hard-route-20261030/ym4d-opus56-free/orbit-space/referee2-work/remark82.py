# Referee checks for Remark 8.2.
# (i) W_J = (s/2) Delta Omega_J / Omega_J : compare the closed formula with a finite-difference Laplacian on the group (links as quaternions),
#     on a ring of 4 blocks (each block has its own 4 links), s = 1.
# (ii) v' = u/(1-u^2) convex on [0,1): third derivative of v positive.
# (iii) critical coupling of the classical ferromagnet with semicircle law, D = 3, from Binder ratios (guide), window claimed: 0.66 .. 1.02.
import math, random, sys, time
pi = math.pi

def qmul(a, b):
    return (a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3],
            a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
            a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1],
            a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0])

def qinv(a):
    return (a[0], -a[1], -a[2], -a[3])

def rq(r):
    v = [r.gauss(0, 1) for _ in range(4)]
    n = math.sqrt(sum(x * x for x in v))
    return tuple(x / n for x in v)

def uplaq(l):       # U1 U2 U3^-1 U4^-1, half trace = real part
    return qmul(qmul(l[0], l[1]), qmul(qinv(l[2]), qinv(l[3])))[0]

def part1():
    r = random.Random(5)
    nb = {0: (1, 3), 1: (0, 2), 2: (1, 3), 3: (2, 0)}
    bonds = [(0, 1), (1, 2), (2, 3), (3, 0)]
    for J in (0.7, 2.0):
        links = [[rq(r) for _ in range(4)] for _ in range(4)]

        def om(ls):
            u = [uplaq(l) for l in ls]
            return math.exp(0.5 * J * sum(u[a] * u[b] for a, b in bonds))
        o0 = om(links)
        h = 1e-3
        lap = 0.0
        for x in range(4):
            for l in range(4):
                for a in range(3):
                    # exp(h T_a), T_a has unit length: angle h/2 in the quaternion
                    e = [math.cos(h / 2), 0, 0, 0]
                    e[1 + a] = math.sin(h / 2)
                    s = -2 * o0
                    for sg in (1, -1):
                        ee = (e[0], sg * e[1], sg * e[2], sg * e[3])
                        ls = [list(q) for q in links]
                        ls[x][l] = qmul(links[x][l], ee)
                        s += om(ls)
                    lap += s / h ** 2
        W = 0.5 * lap / o0
        u = [uplaq(l) for l in links]
        F = 0.5 * (J * J / 4 * sum((1 - u[x] ** 2) * (u[nb[x][0]] + u[nb[x][1]]) ** 2 for x in range(4)) - 3 * J * sum(u[a] * u[b] for a, b in bonds))
        print("W_J, J=%.1f: finite differences %.6f, formula of the text %.6f" % (J, W, F))

def part2():
    v3 = lambda u: 2 * u * (3 + u * u) / (1 - u * u) ** 3
    d = 1e-3
    vp = lambda u: u / (1 - u * u)
    mx = max(abs((vp(u + d) - 2 * vp(u) + vp(u - d)) / d ** 2 / v3(u) - 1) for u in (0.1, 0.3, 0.5, 0.7))
    print("v''' = 2u(3+u^2)/(1-u^2)^3 >= 0 on [0,1): max relative deviation from finite differences %.1e" % mx)

def mc(L, J, secs, seed):
    rnd = random.Random(seed)
    R = rnd.random
    V = L ** 3
    nb = []
    for x in range(V):
        c = [x % L, x // L % L, x // (L * L)]
        l = []
        for i in range(3):
            for s in (1, -1):
                d = c[:]
                d[i] = (d[i] + s) % L
                l.append(d[0] + L * d[1] + L * L * d[2])
        nb.append(l)
    u = [0.3 if seed % 2 else 2 * R() - 1 for _ in range(V)]
    exp = math.exp
    t0 = time.time()
    m2 = m4 = n = 0
    while True:
        for x in range(V):
            a = u[x]
            c = 2 * R() - 1
            S = 0.0
            for y in nb[x]:
                S += u[y]
            r = ((1 - c * c) / (1 - a * a)) ** 0.5 * exp(J * S * (c - a))
            if r >= 1 or R() < r:
                u[x] = c
        for _ in range(3):
            i = int(R() * V)
            inc = {i}
            stack = [i]
            while stack:
                i = stack.pop()
                a = -2 * J * u[i]
                for y in nb[i]:
                    if y not in inc:
                        z = a * u[y]
                        if z < 0 and R() < 1 - exp(z):
                            inc.add(y)
                            stack.append(y)
            for i in inc:
                u[i] = -u[i]
        el = time.time() - t0
        if el < 0.12 * secs:
            continue
        m = sum(u) / V
        m2 += m * m
        m4 += m ** 4
        n += 1
        if el > secs:
            break
    return (m2 / n) ** 2 / (m4 / n), V * m2 / n

part1()
part2()
print("classical ferromagnet, D=3, semicircle law: Q = <M^2>^2/<M^4>, chi = L^3 <M^2>")
for J in (0.70, 0.76, 0.80, 0.84, 0.90, 1.01):
    print("  J=%.2f " % J + "  ".join("L=%d Q=%.4f/%.4f chi=%.2f" % ((L,) + (lambda a, b: (a[0], b[0], (a[1] + b[1]) / 2))(mc(L, J, 6, 1), mc(L, J, 6, 2))) for L in (4, 8, 12)))
    sys.stdout.flush()
