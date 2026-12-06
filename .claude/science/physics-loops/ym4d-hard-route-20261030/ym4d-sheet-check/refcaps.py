"""Item 2/4: reference caps R_i, the scalar derivation, and comparisons with exact counts.

Second derivation path for C_{2i}: exact fibre characteristic polynomials (spectrum_exact)
-> power sums -> 4 + <p_i(v)>; compared with direct arc iteration (counts.json).
"""
import json, itertools
from fractions import Fraction as Fr
import spectrum_exact as SE   # builds fibres; prints its own report

# power sums of all 5184 eigenvalues
NM = 60
tot = [0] * (NM + 1)
for k in SE.chars:
    co, tr = SE.charpoly(SE.fibre(k))
    # Newton recursion for power sums from monic char poly lam^8 + c1 lam^7 + ... + c8
    c = co[1:]
    ps = [8]
    for m in range(1, NM + 1):
        s = 0
        for j in range(1, min(m, 8) + 1):
            if j < m:
                s -= c[j - 1] * ps[m - j]
            else:
                s -= m * c[j - 1]
        ps.append(s)
    for m in range(NM + 1):
        tot[m] += ps[m]
nn = 5184
mom = [Fr(tot[2 * j], nn) for j in range(NM // 2 + 1)]
print('moments <v^j>, j=0..4:', [str(m) for m in mom[:5]])

def p_coeffs(i):
    # p_i as polynomial in v (list of coeffs, index = power)
    P = [[2], [-10, 1]]
    while len(P) <= i:
        a, b = P[-1], P[-2]
        new = [0] * (len(a) + 1)
        for d, x in enumerate(a):
            new[d] += -10 * x; new[d + 1] += x
        for d, x in enumerate(b):
            new[d] += -25 * x
        P.append(new)
    return P[i]

cnt = json.load(open('counts.json'))
C = {int(n): v['sel'][0] for n, v in cnt['C'].items()}
okI = True
for i in range(1, 30):
    pc = p_coeffs(i)
    val = 4 + sum(Fr(x) * mom[d] for d, x in enumerate(pc))
    if val != C[2 * i]:
        okI = False; print('Ihara mismatch at', 2 * i, val, C[2 * i])
print('Ihara identity C_2i = 4 + <p_i(v)> matches arc iteration for i=1..29:', okI)

# scalar derivation
h = Fr(121, 4); m = Fr(1, 1296)
q = lambda v: v * v - 18 * v + 42
q2 = mom[4] - 36 * mom[3] + 408 * mom[2] - 1512 * mom[1] + 1764 * mom[0]
print('<q^2> =', q2)
v5b = h * q2 + m * (36 - h) * q(36) ** 2 - (1764 * mom[1] - 1512 * mom[2] + 408 * mom[3] - 36 * mom[4])
p5 = p_coeffs(5)
print('p5 coeffs', p5)
C10b = 4 + sum(Fr(x) * mom[d] for d, x in enumerate(p5[:5])) + p5[5] * v5b
print('C_10 bound =', C10b, float(C10b), '< 51971:', C10b < 51971, ' exact <v^5> =', mom[5], ' bound', v5b)
ratio = (q2 - m * q(36) ** 2) / q(h) ** 2
print('(3090 - m q(36)^2)/q(h)^2 =', ratio, float(ratio), '< 2/125:', ratio < Fr(2, 125))
# roots of u^2-(h-10)u+25 at h: larger < 19, smaller <= 5
s = h - 10
# larger root < 19 iff 19^2 - s*19 + 25 > 0 and 19 > s/2 ; smaller <= 5 iff 25 - 5s + 25 <= 0 or ...
print('19^2 - 19(h-10) + 25 =', 19 * 19 - 19 * s + 25, '; 5^2 - 5(h-10) + 25 =', 25 - 5 * s + 25, '; (h-10)/2 =', s / 2)
print('2v^2-32v-108 at 20 =', 2 * 400 - 640 - 108, '; q(20) =', q(20), "; q'(20) =", 40 - 18)
# R_i
R = {2: 4, 3: 170, 4: 1428, 5: 51971}
for i in range(6, 40):
    R[i] = 4 + Fr(25 ** i + 1, 1296) + 2 * 5 ** i + Fr(2, 125) * (19 ** i + 5 ** i)
allok = True
for i in range(2, 30):
    ok = C[2 * i] <= R[i]
    allok &= ok
    if i <= 8 or i >= 26:
        print(' i=%d C=%d R=%.6e ratio=%.4f ok=%s' % (i, C[2 * i], float(R[i]), C[2 * i] / float(R[i]), ok))
print('C_2i <= R_i for i=2..29:', allok)
# formula check against exact v-moments for i>=6 is the written proof; also check p_i(h) >= 0 and <= 19^i+5^i
okp = True
for i in range(6, 30):
    pc = p_coeffs(i)
    ph = sum(Fr(x) * h ** d for d, x in enumerate(pc))
    okp &= (0 <= ph <= 19 ** i + 5 ** i)
print('0 <= p_i(h) <= 19^i + 5^i for i=6..29:', okp)
json.dump({str(i): [R[i].numerator if isinstance(R[i], Fr) else R[i], R[i].denominator if isinstance(R[i], Fr) else 1] for i in R}, open('R.json', 'w'))

# D_l^ref formula vs side-6 exact D_l
def Dref(l, caps):
    return 6 * 5 ** l + 16 * sum((l - i) * 5 ** (l - i - 1) * caps[i] for i in range(2, l))
D = {int(l): v['sel'][0] for l, v in cnt['D'].items()}
for l in (12, 28, 29):
    exactcaps = {i: C[2 * i] for i in range(2, l)}
    print('l=%d side6 D=%d  formula(exact side6 C)=%d  D_ref(R)=%.6e  side6 <= D_ref: %s' % (
        l, D[l], Dref(l, exactcaps), float(Dref(l, R)), D[l] <= Dref(l, R)))
