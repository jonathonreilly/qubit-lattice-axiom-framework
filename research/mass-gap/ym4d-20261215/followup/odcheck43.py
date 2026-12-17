"""Exact finite checks for OD43B using SymPy and integer Haar cubature."""
from itertools import product
import sympy as sp

# h=1, one link. For a=x.y under the row, its density is proportional to
# exp(beta*a)*sqrt(1-a*a). Integrate derivatives of
# a^n*(1-a^2)^(3/2)*exp(beta*a) for n=0,1 to get the first three moments.
beta, rho = sp.symbols("beta rho", positive=True)
a, b = sp.symbols("a b")
moments = [1, rho, 1 - 3*rho/beta]
moments.append(rho + (1-4*moments[2])/beta)


def average(poly):
    return sp.factor(sum(coef*moments[i]*moments[j] for (i, j), coef in
                         sp.Poly(sp.expand(poly), a, b).terms()))


# g(x)=x_0. Pg=rho*g. Average over global rotations, so
# E[(g(Y)-g(Z))*r | a,b]=rho*(a-b)/4 for a=x.y, b=x.z.
# The divergence terms are 3*beta*(a-b) and beta^2*(a^2-b^2).
def energy(curvature, density):
    return average(rho*(a-b)/8 * beta*(a-b)*(curvature + density*beta*(a+b)))


target = 3*rho**2/4   # mean |grad x_0|^2 = mean(1-x_0^2)
assert sp.simplify(energy(3, 1)-target) == 0
assert sp.simplify(energy(0, 1)-target) != 0
assert sp.simplify(energy(3, 0)-target) != 0
assert sp.simplify(average((rho**2+(1+a*b)/2-rho*(a+b))/4)
                   - (1-rho**2)/8) == 0
print("one-link identity", target, "residual variance (1-rho^2)/8")
print("missing geometric or density divergence breaks the identity")

# Check the fixed-slice integration by parts used for matrix A. Two S^3
# links. The eight signed axes integrate all polynomials of degree <=3,
# by sign symmetry and covariance I/4. Each integrand has degree <=3 in
# each link separately. Use X_i in {+/-1,+/-i,+/-j,+/-k}.
# The bridge Haar density below is positive and is allowed to be nonconstant.
def mul(x, y):
    u, v, w, t = x
    p, q, r, s = y
    return (u*p-v*q-w*r-t*s, u*q+v*p+w*s-t*r,
            u*r+w*p+t*q-v*s, u*s+t*p+v*r-w*q)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


units = [tuple(int(i == j) for j in range(4)) for i in range(4)]
axes = units + [tuple(-x for x in v) for v in units]
W = [(1, 2, -1, 3), (2, -3, 2, 1)]
A = [[(1 + (i+2)*(j+2)) % 7 - 2 for j in range(6)] for i in range(6)]
lhs = geometric = density = off_block = 0
for X in product(axes, repeat=2):
    # f=x_1[2]+2*x_2[1]+x_1[3]*x_2[0]
    # p=4+x_1[0]+x_2[2]+x_1[1]*x_2[3]
    x, y = X
    f = x[2]+2*y[1]+x[3]*y[0]
    p = 4+x[0]+y[2]+x[1]*y[3]
    assert p > 0
    df = [(0, 0, 1, y[0]), (x[3], 2, 0, 0)]
    dp = [(1, y[3], 0, 0), (0, 0, 1, x[1])]
    frame = [mul(q, e) for q in X for e in units[1:]]
    U = [dot(z, W[i//3]) for i, z in enumerate(frame)]
    for i, v in enumerate(frame):
        s = i//3
        for j, c in enumerate(A[i]):
            part = c*U[j]*dot(v, df[s])*p
            lhs += part
            density -= c*U[j]*dot(v, dp[s])*f
            if j//3 == s:
                geometric -= c*dot(mul(v, units[j%3+1]), W[s])*f*p
            else:
                off_block += part
assert lhs == geometric + density
assert geometric and density and off_block
print("two-link Haar cubature, common denominator 64")
print("derivative", lhs, "geometric", geometric, "density", density,
      "cross-block derivative", off_block)

# A finite subgroup of SO(3) with scalar commutant. Its exact averaging
# checks the color-block inequality on two vertices with three links each.
rotations = []
for k in range(3):
    for a, b in product((-1, 1), repeat=2):
        rotations.append(sp.diag(a, b, a*b) * sp.Matrix(
            [[int((i+k) % 3 == j) for j in range(3)] for i in range(3)]))
assert sum(rotations, sp.zeros(3)) == sp.zeros(3)
samples = [sp.Matrix([2, 0, 1, -1, 2, 1, 1, 1, 3]),
           sp.Matrix([-1, 1, 2, 3, 0, 1, 1, 2, 2])]
blocks = []
profile = 0
for sample in samples:
    blocks.append(sum(((u := sp.diag(R, R, R)*sample)*u.T for R in rotations),
                      sp.zeros(9))/len(rotations))
    profile += sum(sum(t*t for t in sample[i:i+3])**2 for i in range(0, 9, 3))
B = sp.diag(*blocks)
raw = samples[0].col_join(samples[1])
assert (B*B).trace() <= profile < raw.dot(raw)**2
print("color-block HS^2", (B*B).trace(), "profile", profile,
      "before averaging", raw.dot(raw)**2)

# Slow symmetric sign S with correlation 1-p, independently refreshed
# Bernoulli bit B of mean b, mark F=S*(-1)^B. P^j F is proportional to S
# from step 1. The relative size of the squared sign defect matters in (8).
from fractions import Fraction


def normalized_loss_ratios(p, b):
    slow = 1-p
    overlap = (1-2*b)**2
    energy = 1-slow*overlap
    defect = (1-slow)**2*overlap + 1-overlap
    d0 = 1-slow**2*overlap
    dj = 1-slow**2
    assert d0 == 2*energy-defect
    return d0/(2*energy), dj/(2*energy)


for n in (20, 50, 100, 1000):
    p = Fraction(1, 2**n)
    early, late = normalized_loss_ratios(p, p/n)
    assert 1-Fraction(5, n) <= late <= early <= 1
    bad_early, bad_late = normalized_loss_ratios(p, p)
    assert bad_late < Fraction(1, 4)
print("finite all-wait model, normalized loss within 5/n when b=p/n")
print("negative control b=p, normalized late loss below 1/4")
