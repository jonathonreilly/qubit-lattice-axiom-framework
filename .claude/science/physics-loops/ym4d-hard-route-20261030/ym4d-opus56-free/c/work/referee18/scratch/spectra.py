# (Ch) and C.1(d) as statements on two positive spectra with Tr T_tw^k <= Tr T^k for all integers k>=1.
# Extremal case: T=(1), T_tw=(1/N,...,1/N): g(M)=(M-1)log N, equality in (Ch) at M=1 for every M', and in C.1(d).
import math, random
rnd = random.Random(5)
def lz(sp, k): return math.log(math.fsum(x**k for x in sp))
res = {}
def ck(nm, l, r, info):
    t = res.setdefault(nm, [0, 0, -1, None]); t[0] += 1
    if l > r+1e-11*(1+abs(r)): t[1] += 1
    if r > 1e-9 and l/r > t[2]: t[2] = l/r; t[3] = info
for t in range(30000):
    N = rnd.randint(1, 6); amp = 10**rnd.uniform(-4, 0)
    T = [1.0]+[rnd.random()*rnd.choice([amp, amp, 1]) for _ in range(rnd.randint(0, 4))]
    Y = [1.0/N*(1-amp*rnd.random()) for _ in range(N)]+[rnd.random()*amp/N for _ in range(rnd.randint(0, 3))]
    s = min(1.0, min((sum(x**k for x in T)/sum(y**k for y in Y))**(1.0/k) for k in range(1, 60)), 1/max(Y))
    if rnd.random() < .5: s *= rnd.uniform(.9, 1)
    Y = [y*s for y in Y]
    g = lambda M: lz(T, M)-lz(Y, M)
    S = lambda M: sum(x**M for x in T[1:])
    for M in (1, 2, 3):
        d = 2*lz(T, M)-lz(T, 2*M)
        ck("C.1(d)", g(4*M), 3*g(2*M)+d, None); ck("CONTROL C.1(d) with 2.97", g(4*M), 2.97*g(2*M)+d, None)
        for Mp in range(2*M+1, 9*M, 2):
            f = Mp/M-1
            ck("(Ch), M'>2M", g(Mp), f*(g(2*M)+math.log1p(S(M))), (M, Mp, N))
            ck("CONTROL (Ch) with M'/M-1.03", g(Mp), (f-.03)*(g(2*M)+math.log1p(S(M))), None)
            ck("CONTROL (Ch) without S_i(M)", g(Mp), f*g(2*M), None)
            ck("CONTROL (Ch) with S_i(2M)", g(Mp), f*(g(2*M)+math.log1p(S(2*M))), None)
for k, v in res.items(): print("%-32s tests %7d  violations %6d  max lhs/rhs %.4f" % (k, v[0], v[1], v[2]))
