# Referee I: Theorem 1 (a)-(d) and Lemma 1.3 for D = 2, 3, 4 on an exactly solvable family that satisfies (T):
# nc free massive lattice scalar fields with direction-dependent couplings c_i,
#   Z(b) = prod_k ( m2 + sum_i 4 c_i sin^2(pi k_i/b_i) )^{-nc/2}   (sides 1 and 2 = self-loops and double bonds, included).
# Very elongated boxes are included on purpose.
import math, itertools, random
random.seed(11)
K = {2: 13.0, 3: 57.0, 4: 244.0}; EPS = {2: 1 / 50, 3: 1e-3, 4: 1e-3}

class Model:
    def __init__(s, D, m2, c, nc): s.D, s.m2, s.c, s.nc, s.memo = D, m2, c, nc, {}
    def modes(s, b, i):
        # list of omega over the momenta transverse to direction i
        ax = [[4 * s.c[j] * math.sin(math.pi * k / b[j]) ** 2 for k in range(b[j])] for j in range(s.D) if j != i]
        out = [0.0]
        for a in ax: out = [x + y for x in out for y in a]
        return [2 * math.asinh(math.sqrt((s.m2 + x) / s.c[i]) / 2) for x in out]
    def Fe(s, b):
        # returns (F(b)); uses the direction with the largest side as "time"; prod_k (2cosh w - 2cos k) c = c^b e^{bw}(1-e^{-bw})^2
        b = tuple(b)
        if b in s.memo: return s.memo[b]
        i = max(range(s.D), key=lambda j: b[j])
        om = s.modes(b, i); L = b[i]
        v = -0.5 * s.nc * math.fsum([L * math.log(s.c[i]) + L * w + 2 * math.log(-math.expm1(-L * w)) for w in om])
        s.memo[b] = v
        return v
    def s_i(s, b, i):
        om = s.modes(b, i)
        return math.expm1(-s.nc * math.fsum(math.log(-math.expm1(-b[i] * w)) for w in om))
    def gap(s, b, i): return min(s.modes(b, i))

def Psi(D, x):
    Q = x; r = 0
    for k in range(1, D + 1):
        r += 2 ** (D - k + 1) * math.expm1(Q) ** 2
        Q = 2 * Q + 2 * math.expm1(Q) ** 2
    return r

tot = 0; viol = {}
def chk(name, ok):
    if not ok: viol[name] = viol.get(name, 0) + 1
tight = {}
def tm(name, r): tight[name] = max(tight.get(name, 0), r)

for trial in range(420):
    D = random.choice([2, 2, 3, 3, 4])
    amax = {2: 9, 3: 5, 4: 3}[D]
    a = [random.randint(1, amax) for _ in range(D)]
    if random.random() < 0.4: a[random.randrange(D)] *= {2: 5, 3: 3, 4: 2}[D]
    c = [10 ** random.uniform(-1, 1) for _ in range(D)]
    nc = random.choice([1, 2, 3])
    # choose m2 so that Phi(a) is at or a little below the threshold
    target = EPS[D] * random.uniform(0.2, 1.0)
    lo, hi = -8.0, 8.0
    def Phi(M, b): return 2 ** D * M.Fe(b) - M.Fe([2 * x for x in b])
    for _ in range(40):
        mid = (lo + hi) / 2
        if Phi(Model(D, 10 ** mid, c, nc), a) > target: lo = mid
        else: hi = mid
    M = Model(D, 10 ** hi, c, nc)
    x = Phi(M, a)
    if not (0 < x <= EPS[D]): continue
    tot += 1
    th = K[D] * x
    P2 = Phi(M, [2 * y for y in a])
    chk('Phi(2a)<=Psi', P2 <= Psi(D, x) + 1e-10); chk('Psi<=K x^2', Psi(D, x) <= K[D] * x * x)
    tm('Phi(2a)/(K Phi^2)', P2 / (K[D] * x * x))
    # Lemma 1.3
    Q = [x]
    for _ in range(D): Q.append(2 * Q[-1] + 2 * math.expm1(Q[-1]) ** 2)
    for i in range(D):
        oth = [j for j in range(D) if j != i]
        for r in range(D):
            for J in itertools.combinations(oth, r):
                b = [2 * y for y in a]; b[i] = a[i]
                for j in J: b[j] = 4 * a[j]
                bb = b[:]; bb[i] *= 2
                p = 2 * M.Fe(b) - M.Fe(bb)
                chk('Lemma1.3', p <= Q[r] + 1e-10); tm('Lemma1.3', p / Q[r])
    # f from the spectrum of a huge box: use E(2^k a) recursion: f = lim F(2^k a)/|2^k a|; two or three doublings are enough
    n = {2: 4, 3: 3, 4: 2}[D]
    big = [2 ** n * y for y in a]
    vol = math.prod(big); f = M.Fe(big) / vol
    err = th ** (2 ** n) / K[D] / vol          # error of f, times |b| below it is negligible
    for _ in range(12):
        k = random.choice([0, 0, 1]) if D < 4 else 0
        b = [random.randint(2 ** k * y, 2 ** (k + 1) * y) for y in a]
        E = M.Fe(b) - f * math.prod(b)
        up = (2 ** D / (2 ** D - 1)) / K[D] * th ** (2 ** k)
        chk('E<=bound', E <= up + 1e-9); tm('E/bound', E / up)
        for i in range(D):
            si = M.s_i(b, i)
            chk('(c) s_i<=theta^{2^k}', si <= th ** (2 ** k) + 1e-12); tm('(c)', si / th ** (2 ** k))
            chk('(c) gap', M.gap(b, i) >= math.log(1 / th) / a[i] - 1e-12)
    for _ in range(12):
        b = [random.choice([1, 1, 2, 3, random.randint(1, 2 * y + 3)]) for y in a]
        E = M.Fe(b) - f * math.prod(b)
        chk('E>=0', E >= -1e-8 * max(1, abs(M.Fe(b))))
print("models:", tot, " violations:", viol)
for k_, v in tight.items(): print("   largest ratio", k_, "%.4f" % v)
