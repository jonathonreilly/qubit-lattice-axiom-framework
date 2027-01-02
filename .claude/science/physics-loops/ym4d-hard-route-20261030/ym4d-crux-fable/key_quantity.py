# ym4d-crux-fable/key_quantity.py (row 2127).  Run: python3 -I key_quantity.py
# Criterion C2: Q(beta) = max_{beta'} b_1(beta') (1 - rho_floor(beta'))^9 / b_1(beta),
# rho_floor = 4 r^6/(1 + 4 r^6), r = r_1 = I_2/I_1.  Exact rational brackets only.
from fractions import Fraction as Fr

def r1_bracket(b, K=14):
    # R_i = I_{i+1}/I_i = b/(2i+2 + b R_{i+1}), 0 < R_K < b/(2K+2); each map is decreasing.
    lo, hi = Fr(0), b/(2*K+2)
    for i in range(K-1, 0, -1):
        lo, hi = b/(2*i+2 + b*hi), b/(2*i+2 + b*lo)
    return lo, hi
def r1_series(b, J=30):
    # independent path: partial sums of I_nu(b) = sum (b/2)^(2j+nu)/(j!(j+nu)!), tail by a geometric bound
    def I(nu):
        s = Fr(0); term = (b/2)**nu
        f = 1
        for k in range(1, nu+1): f *= k
        term = term / f
        for j in range(J):
            s += term
            term = term * (b/2)**2 / ((j+1)*(j+1+nu))
        tail = term / (1 - (b/2)**2 / ((J+1)*(J+1+nu)))
        return s, s + tail
    (l1,h1),(l2,h2) = I(1), I(2)
    return l2/h1, h2/l1

def show(x, d=9): return str(int(x*10**d)) + 'e-' + str(d)

for b in (Fr(7,10), Fr(4,5), Fr(1), Fr(5,4), Fr(2)):
    lo, hi = r1_bracket(b); slo, shi = r1_series(b)
    assert lo <= shi and slo <= hi, 'the two enclosures of r_1 do not overlap'
    print('r_1(%s) in [%s, %s] (continued fraction), series enclosure overlaps: True' % (b, show(lo,12), show(hi,12)))
# known value used as an outside check: I_1(1) = 0.565159..., I_2(1) = 0.135747...  -> r_1(1) = 0.24019...
lo, hi = r1_bracket(Fr(1)); assert Fr(24019,100000) < lo and hi < Fr(24020,100000)

def f_bounds(bp):
    lo, hi = r1_bracket(bp)
    flo = lo / (1 + 4*hi**6)**9
    fhi = hi / (1 + 4*lo**6)**9
    return flo, fhi, lo, hi

print()
print('C2 table.  need(beta, beta\') = 1 - (b_1(beta)/b_1(beta\'))^(1/9) is the largest density input that closes the arithmetic.')
for b in (Fr(7,10), Fr(4,5), Fr(1)):
    rlo, rhi = r1_bracket(b)
    best = None
    for j in range(0, 41):
        bp = b + Fr(j,20)
        flo, fhi, lo, hi = f_bounds(bp)
        qlo, qhi = flo/rhi, fhi/rlo
        if best is None or qlo > best[0]: best = (qlo, qhi, bp, lo, hi)
    qlo, qhi, bp, lo, hi = best
    floor_hi = 4*hi**6/(1+4*hi**6)
    # need >= 1 - (rhi/lo)^(1/9); certify a rational lower bound n with (1-n)^9 >= rhi/lo
    n = Fr(0)
    for k in range(1, 400):
        t = Fr(k, 2000)
        if (1-t)**9 >= rhi/lo: n = t
    print('beta = %s: Q in [%s, %s], best beta\' = %s, r_1(beta\') <= %s, rho_floor(beta\') <= %s, need(beta, beta\') >= %s'
          % (b, show(qlo,6), show(qhi,6), bp, show(hi,6), show(floor_hi,6), n))
    print('   decision:', 'Q > 1 certified: the necessary test does not kill at this beta' if qlo > 1 else ('Q <= 1 certified: KILL' if qhi <= 1 else 'undecided'))
