"""Exact rational checks for row 1908 section 3 (Watson integral 3*I_3).

All decisions use integers or Fractions. Floats are printed as guides only.
p_{2n} = W(2n)/6^{2n}, W(2n) = closed walks of length 2n on Z^3.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt

def walks(n):  # closed 2n-step walks on Z^3
    return comb(2*n, n) * sum(comb(n, j)**2 * comb(2*j, j) for j in range(n+1))

def walks_multinomial(n):  # the source's formula
    return sum(factorial(2*n) // (factorial(a)**2 * factorial(b)**2 * factorial(n-a-b)**2)
               for a in range(n+1) for b in range(n+1-a))

ok = True
def chk(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

first = [walks(n) for n in range(5)]
chk("first five walk counts 1,6,90,1860,44730", first == [1, 6, 90, 1860, 44730])
chk("multinomial formula agrees n<=12", all(walks(n) == walks_multinomial(n) for n in range(13)))
S = sum(F(walks(n), 6**(2*n)) for n in range(5))
chk("S = 2187882/1679616", S == F(2187882, 1679616))
chk("651/500 < S < 131/100", F(651, 500) < S < F(131, 100))
ball = F(1)
for j in range(1, 11):
    ball *= F(2*j, 2*j+1)
chk("prod 2j/(2j+1), j<=10, = 262144/969969", ball == F(262144, 969969))
chk("262144/969969 > 27/100", ball > F(27, 100))
chk("(22/9)^2 < 6", F(22, 9)**2 < 6)
chk("(22/7)^2 < 10", F(22, 7)**2 < 10)
chk("3*(22/9)/10 = 11/15", 3*F(22, 9)/10 == F(11, 15))
chk("651/500 + (11/15)(27/100) = 3/2", F(651, 500) + F(11, 15)*F(27, 100) == F(3, 2))
chk("3*pi/32 < 121/400 via pi<22/7", 3*F(22, 7)/32 < F(121, 400))
chk("11/20 + 1/20 = 3/5", F(11, 20) + F(1, 20) == F(3, 5))
e_part = sum(F(10, 3)**j / factorial(j) for j in range(6))
chk("sum_{j<=5} (10/3)^j/j! > 24", e_part > 24)
chk("24^2 > 100*5 (24 > 10 sqrt 5)", 24**2 > 500)
chk("2*(3/5)^3 = 54/125", 2*F(3, 5)**3 == F(54, 125))
chk("131/100 + 54/125 < 9/5", F(131, 100) + F(54, 125) < F(9, 5))

# Data-path check of the source's bound p_{2n} < 54/(125 n^{3/2}) for 5<=n<=300
bad = [n for n in range(5, 301)
       if not (F(walks(n), 6**(2*n))**2 * n**3 < F(54, 125)**2)]
chk("exact p_{2n}^2 n^3 < (54/125)^2 for 5<=n<=300", not bad)

# Independent lower bound: partial sums S_N <= 3 I_3 (remainder E[phi^{2N+2}/(1-phi^2)] >= 0)
num, N = 0, -1
target = F(3, 2)
partial = F(0)
while partial <= target:
    N += 1
    partial += F(walks(N), 6**(2*N))
    if N > 3000:
        break
chk(f"exact partial sum exceeds 3/2 at N={N}", partial > target)
print("  guide: S_N =", float(partial))

# Independent weaker upper bound: 1-cos t >= 2t^2/pi^2 on [0,pi] gives
# J_n <= sqrt(3 pi/(16 n)), so p_{2n} <= 2 (3pi/16)^{3/2} n^{-3/2} for all n >= 1.
# Tail sum_{n>M} n^{-3/2} <= 2/sqrt(M).  Use pi < 22/7, (33/56)^{3/2} < c.
M = 100
SM = sum(F(walks(n), 6**(2*n)) for n in range(M+1))
c = F(46, 100)
chk("c^2 > (33/56)^3 so (3pi/16)^{3/2} < c", c**2 > F(33, 56)**3)
tail = 2*c*2/F(isqrt(M))
chk("sqrt(M) exact", isqrt(M)**2 == M)
upper = SM + tail
chk(f"S_{M} + tail < 9/5", upper < F(9, 5))
print("  guide: S_M =", float(SM), " upper =", float(upper))
print("ALL PASS" if ok else "SOME FAIL")
