# exponents of the length, 2D O(4) model with weight exp(J s.s'), and 4D SU(2) with weight exp(beta x_p)
# drop of the coupling per Migdal-Kadanoff step from the heat-kernel weight:
#   moving n parallel bonds: 1/t -> n/t - (n-1)(N-2)/6 ; n in series: t -> n t
# 2D spins: n = b ; 4D gauge: n = b^2
import math
def numeric_drop(n, J, N=4):
    # exact: S^3 weights exp(J cos th); effective coupling read from the ratio of the two lowest characters after one more step is messy,
    # so compare fixed-point style: apply the map twice and find J' with the same later flow (as in mk_drop.py). Here only the formula.
    return (N-2)*(1-1/n)/6
for b in (2,3,4):
    true2=(4-2)/(2*math.pi)*math.log(b); mk2=numeric_drop(b,None)
    true4=11/(3*math.pi**2)*math.log(b); mk4=numeric_drop(b*b,None)
    print(f"b={b}: 2D O(4) true {true2:.4f} map {mk2:.4f} ratio {true2/mk2:.3f} exponents {math.log(b)/true2:.3f} {math.log(b)/mk2:.3f} | 4D SU(2) true {true4:.4f} map {mk4:.4f} ratio {true4/mk4:.3f} exponents {math.log(b)/true4:.3f} {math.log(b)/mk4:.3f}")
