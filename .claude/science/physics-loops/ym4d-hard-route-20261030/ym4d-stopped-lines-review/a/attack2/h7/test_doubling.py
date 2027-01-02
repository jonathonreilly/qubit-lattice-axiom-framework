# Test D (task H7): Proposition A of B_PROOF in an exactly solvable 4D model with a positive transfer matrix in EVERY direction:
# the free massive lattice field.  log Z(n0;w) = sum_k [ -n0 E_k/2 - log(1 - exp(-n0 E_k)) ],  2 cosh E_k = 2 + m^2 + sum_i (2 - 2 cos(2 pi k_i/w_i)).
import math, itertools, functools
def run(m, L):
    @functools.lru_cache(None)
    def en(w):
        c = [[2-2*math.cos(2*math.pi*k/x) for k in range(x)] for x in w]
        out = {}
        for a in c[0]:
            for b in c[1]:
                for d in c[2]:
                    s = a+b+d+m*m; out[round(s, 12)] = out.get(round(s, 12), 0)+1
        return [(2*math.asinh(math.sqrt(s)/2), n) for s, n in out.items()]
    def S(n, w): return math.expm1(sum(-k*math.log1p(-math.exp(-n*E)) for E, k in en(tuple(sorted(w)))))
    def ls(n, w): return sum(-k*math.log1p(-math.exp(-n*E)) for E, k in en(tuple(sorted(w))))
    def p(n, w): return 2*ls(n, w)-ls(2*n, w)
    def D(n): return 8*p(n, (n, n, n))+4*p(n, (2*n, n, n))+2*p(n, (2*n, 2*n, n))+p(n, (2*n, 2*n, 2*n))
    def logZ(n, w): return sum(k*(-n*E/2-math.log1p(-math.exp(-n*E))) for E, k in en(tuple(sorted(w))))
    # exchange identity (f) and the telescoping (g), directly from log Z
    a, b = 3, 4; w = (5, 3)
    q = lambda n, w: 2*logZ(n, w)-logZ(2*n, w)
    ex = q(a, (2*b,)+w)-(2*q(a, (b,)+w)-2*q(b, (a,)+w)+q(b, (2*a,)+w))
    tel = 16*logZ(L, (L,)*3)-logZ(2*L, (2*L,)*3)-D(L)
    d1, d2 = D(L), D(2*L)
    mp = ms = 0
    for w in itertools.combinations_with_replacement(range(L, 4*L+1), 3):
        mp = max(mp, p(L, w)); ms = max(ms, S(L, w))
    sup = max(S(L, w) for w in itertools.combinations_with_replacement((L, 2*L), 3))
    print("m=%.2f L=%d  exchange defect %.1e  telescoping defect %.1e | D(L)=%.3e D(2L)=%.3e  D(2L)/(2431 D(L)^2)=%.2e | max p/D=%.3f (<1728) max S/D=%.3f (<2000) D/(30 sup S)=%.3f (<=1)"
          % (m, L, ex, tel, d1, d2, d2/(2431*d1*d1), mp/d1, ms/d1, d1/(30*sup)))
    if d1 <= 2**-13:
        gap = 2*math.asinh(m/2)
        print("      test passed at L=%d: guaranteed gap log(1/(2431 D))/L = %.4f, true gap %.4f, (log 2)/L = %.4f" % (L, math.log(1/(2431*d1))/L, gap, math.log(2)/L))
for m, L in ((0.8, 4), (1.6, 4), (2.6, 4), (4.0, 4), (1.6, 6), (2.6, 6), (4.0, 6), (9.0, 4)): run(m, L)
