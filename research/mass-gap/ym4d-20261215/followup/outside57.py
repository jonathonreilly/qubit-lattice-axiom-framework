"""OD57 finite geometry, rational inequalities and adverse controls. Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, expm1, log, tanh

s = tuple(map(int, "0023312112133200"))
dirs = range(4)


def field(edge, mask=0):
    x, _ = edge
    return s[sum((v % 2) << j for j, v in enumerate(x)) ^ mask]


def tag(edge, mask=3):
    return ("F" if field(edge) == edge[1] else
            "A" if field(edge, mask) == edge[1] else "R")


def move(x, i, delta=1):
    return tuple(n + delta*(j == i) for j, n in enumerate(x))


def square(x, i, j):
    return ((x, i), (move(x, i), j), (move(x, j), i), (x, j))


def incident(edge):
    x, i = edge
    for j in dirs:
        if j != i:
            yield square(x, i, j)
            yield square(move(x, j, -1), i, j)


def verify_geometry(mask):
    counts = Counter()
    for x in product(range(2), repeat=4):
        i = field((x, 0))
        assert field((move(x, i), 0)) == i
        for j, k in combinations(dirs, 2):
            assert sorted(tag(a, mask) for a in square(x, j, k)) == list("AFRR")
        for j in dirs:
            root = (x, j)
            if tag(root, mask) != "R":
                continue
            stars = [a for face in incident(root) for a in face if tag(a, mask) == "A"]
            assert len(set(stars)) == len(stars) == 6
            pairs = [tuple(a for a in face if tag(a, mask) == "R")
                     for u in stars for face in incident(u)]
            assert len(pairs) == 36 and all(len(p) == 2 for p in pairs)
            occ = Counter(a for p in pairs for a in p)
            assert occ[root] == 6
            private = Counter(sum(occ[a] == 1 for a in p) for p in pairs if root not in p)
            counts[tuple(sorted(private.items()))] += 1
    return counts


geo = verify_geometry(3)
assert geo == {((1, 20), (2, 10)): 32}
try:
    verify_geometry(1)
except AssertionError:
    pass
else:
    raise ArithmeticError("overlapping fields escaped detection")
print("32 retained residues, private counts", dict(geo), "overlap rejected")

b = F(21, 50)
rmax = 5*b
h = 6*b*rmax/4
assert h == F("1.323")
assert 2/(6+h*h/8) > (1+4*h*h/25)/4
a = 3*h/2
lam = F("2.7")
assert (3-lam)*(8-a-lam) > a*a/4


def haar(k):
    return F(factorial(2*k), 4**k*factorial(k)*factorial(k+1))


m4 = (sum(h**(2*k)*haar(k+2)/factorial(2*k) for k in range(6)) +
      2*h**12/factorial(12))/(1+h*h/8)
W, S = F(".05"), F(".305")
assert m4 < F(".17") and 1/(4*lam) < S*S and 6*(b*rmax)**2/96 <= W
D = 1-W*(F(1,4)+h*h/16)
C = ((1-W/2)/4 + W*S/2)/(1-W/4) + S*W**2/(4*D**2)
assert (1-W/2)*(1-W/4)/120 > W*((1-W/2)/4 + W*S/2)/16
assert D >= F(".982") and C < F(".255") and F(".17") < lam*(D*F(".26"))**2
print("tilted fourth moment upper %.9f, linear covariance upper %.9f" % (m4, C))


def linear(r):
    return F(".255")*(F(1, 4)-r*r/(96+6*r*r))


def nonlinear(r):
    return F(".26")*2*b*r/96


direct = linear(rmax)+nonlinear(rmax)
indirect = max(linear(F(i, 1000)) + nonlinear(F(i+1, 1000))*(1+F(i+1,1000)**2/8)
               for i in range(2100))
assert direct < F(".0594") and indirect < F(".0644")
upper = b*b*(30*F(".0594")+60*F(".0644"))
assert upper < F(".996")
assert F(43,100)**2*(30*direct+60*indirect) > 1  # frozen rates fail if extrapolated
print("direct %.9f, indirect %.9f, rounded row %.9f" % (direct, indirect, upper))

t = F(24, 59)
assert 10*t/(4+t/6) == 1
# Form the two true thermal partitions directly from reversible bit kernels.
for eps in (F(1, 3), F(1, 10**12)):
    for r in (F(1, 10), F(9999, 10000)):
        pi = (1-eps, eps)
        K = [[r*(i == j) + (1-r)*pi[j] for j in (0,1)] for i in (0,1)]
        z = sum(K[i][i] for i in (0,1))
        z2 = sum(K[i][j]*K[j][i] for i in (0,1) for j in (0,1))
        assert z2/z**2 == (1+r*r)/(1+r)**2
        if r > F(1,2) and eps < F(1,10**8):
            assert 2*eps < F(1,10**8) and z2/z**2 < F(501,1000)
        if r < F(1,2):
            assert z2/z**2 > F(4,5)
print("fast / hidden bit purity %.9f / %.9f, oscillator log cost %.9f" %
      (101/121, z2/z**2, -log(tanh(1/8))))
# Deliberately huge even side, analytic upper at one fixed lattice coupling.
M = 100000
B = M - 200
H = 4100 * B * (4*M)**3 * .996**(B//4-6)
print("M=100000, n=4M, L=100, D upper (float) %.8g" % (8*expm1(H)))
