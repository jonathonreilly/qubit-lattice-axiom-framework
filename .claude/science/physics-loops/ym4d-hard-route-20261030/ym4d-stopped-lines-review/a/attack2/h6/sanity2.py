"""Second sanity check for report H6: (a) the atomic measure of P:515-541 violates Z(v)<=A;
(b) the sum behind point 6 of the report, on that measure.
Run: python3 -I work/attack2/h6/sanity2.py      (standard library, log space)
Only leading powers are used: an atom of rho at s=m^2 with weight r gives
 w(v)^2 += r s (2pi/3) int_0^{sqrt(v^2-s)} k^6/sqrt(s+k^2) dk,   y(t)^2 += t^10 r s (2pi/3) int k^6/E e^{-2tE} dk
"""
import math

def simpson(f, a, b, n=600):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3

def J(x):   # int_0^{sqrt(1-x^2)} k^6/sqrt(x^2+k^2) dk, x=m/v<1
    if x >= 1: return 0.0
    K = math.sqrt(1 - x * x)
    return simpson(lambda k: k ** 6 / math.sqrt(x * x + k * k) if k > 0 else 0.0, 0, K)

def Iy(z):  # z = t m : int k^6/sqrt(z^2+k^2) e^{-2 sqrt(z^2+k^2)} dk   (units of 1/t)
    return simpson(lambda k: k ** 6 / math.sqrt(z * z + k * k) * math.exp(-2 * math.sqrt(z * z + k * k)) if k > 0 else 0.0, 0, 30, 3000)

def lse(v):
    v = [q for q in v if q > -1e299]
    if not v: return -1e300
    m = max(v); return m + math.log(sum(math.exp(q - m) for q in v))

def atoms(lu1, n):
    L = [lu1]
    for _ in range(n - 1):
        L.append(4 / 3 * L[-1] + 2 * math.log(L[-1]))
    return L          # log u_j

def lw2(lv, A):       # log w(v)^2 ; continuum ds on s>=1 : use w^2 ~ (2pi/3) * int_1^{v^2} s v^6 J ds
    out = []
    for lu in A:
        x = -lu - lv      # log(m/v)
        if x < 0:
            j = J(math.exp(x)) if x > -300 else J(0)
            if j > 0: out.append(-lu - 2 * lu + 6 * lv + math.log(2 * math.pi / 3 * j))
    if lv > 0:
        # continuum, crude upper estimate (pi/9) v^6 * (v^4-1)/2
        t = 4 * lv
        d = t + math.log1p(-math.exp(-t)) if t < 700 else t
        out.append(math.log(math.pi / 18) + 6 * lv + d)
    return lse(out)

def ly2(lt, A):
    out = []
    for lu in A:
        z = lt - lu
        if z < 7:
            iv = Iy(math.exp(z)) if z > -300 else Iy(0)
            if iv > 0: out.append(10 * lt - 3 * lu - 6 * lt + math.log(2 * math.pi / 3 * iv))
        # beyond: exponentially small
    if lt < 7:
        # continuum s>=1: t^4 int s ds I(t^2 s) , numeric
        t = math.exp(lt)
        g = lambda s: s * 2 * math.pi / 3 * Iy(t * math.sqrt(s))
        c = simpson(lambda q: g(math.exp(q)) * math.exp(q), 0, max(2 * (3.5 - lt), 0.1), 60)
        if c > 0: out.append(4 * lt + math.log(c))
    return lse(out)

A = atoms(20.0, 16)
print("log u_j:", ["%.0f" % a for a in A])
K = 4.0
print(" j   log t       y(t)        Z at v=1/t   (dips t=K u_j log u_j)")
for j in range(0, 14):
    lt = A[j] + math.log(K * A[j])
    y = math.exp(0.5 * ly2(lt, A))
    Z = 0.0
    for i in range(0, 60):
        lv = -lt + i * math.log(2)
        Z += 2.0 ** (-i - 1) * (5 * lv - 0.5 * lw2(lv, A))
    print("%2d  %8.1f   %.3e   %.3f" % (j, lt, y, Z))
