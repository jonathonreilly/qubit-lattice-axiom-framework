from fractions import Fraction as Q
import math
a, b, q = Q(3,200), Q(1,1000), 256
def exp_neg_upper(y, J=400):  # e^{-y} <= 1/sum_{j<=J} y^j/j!
    s = Q(0); t = Q(1)
    for j in range(J+1):
        s += t; t = t*y/(j+1)
    return 1/s
# cubic defect: |defect| <= 16 q^4 n^4 a e^{-b n}, need <= (q-1)/81; find smallest even n (guide by float, certify exactly)
f = lambda n: 16*q**4*n**4*float(a)*math.exp(-n/1000) - (q-1)/81
n = 4000
while f(n) > 0: n += 2
print('float guide: smallest even n with bound <= (q-1)/81:', n)
for nn in (n, 70000):
    val = 16*q**4*Q(nn)**4*a*exp_neg_upper(Q(nn)*b, J=600)
    print(nn, 'certified:', val <= Q(q-1, 81))
# Theorem S seed at h=18000: 128 h^4 a e^{-4bh} <= 1/10084
h = 18000
print('Theorem S: 128 h^4 a 2^-72 < 1/10084:', 128*Q(h)**4*a*Q(1, 2**72) < Q(1, 10084),
      ' with e^-72 instead (float):', 128*h**4*float(a)*math.exp(-72))
