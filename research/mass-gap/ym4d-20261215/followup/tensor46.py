"""TF46 self-tests. Exact finite algebra, then elementary numerical controls."""
from fractions import Fraction as F
from math import cos, exp, expm1, log, pi, sin, sqrt

# A signed derivative of a row is allowed to point in any zero-sum direction.
x = list(map(F, [-19, -5, -1, 0, 1, 4, 7, 12])) + [F(-1, 8), F(1, 16)]
p = [F(i + 1, 55) for i in range(len(x))]
dp = [F(2 * i - 9, 31) for i in range(len(x))]
assert sum(p) == 1 and sum(dp) == 0
dot = lambda u, v: sum(a * b for a, b in zip(u, v))
variance = dot(p, [t * t for t in x]) - dot(p, x) ** 2
seen = set()
cost = deriv = mass = gradcost = F(0)
rects = 0
for h in range(-12, 9):
    length = F(2) ** h
    bins = [t // length for t in x]
    for i in sorted(set(bins)):
        for j in sorted(set(bins)):
            if i - j < 2 or i // 2 - j // 2 >= 2:
                continue
            rects += 1
            t = (i + j + 1) * length / 2
            for r, y in enumerate(x):
                for s, z in enumerate(x):
                    if (bins[r], bins[s]) == (i, j):
                        assert (r, s) not in seen and length <= y-z <= 4*length
                        seen.add((r, s))
            for first in (0, 1):
                u = [F(k == i) * ((v-t)/(4*length) if first else 1)
                     for k, v in zip(bins, x)]
                v = [F(k == j) * (1 if first else (t-w)/(4*length))
                     for k, w in zip(bins, x)]
                a, b = dot(p, u), dot(p, v)
                q = a * b
                S = dot(dp, u)/a - dot(dp, v)/b
                mass += q
                deriv += 4*length*q*S
                cost += (4*length)**2*q
                gradcost += (4*length)**2*q*S*S
assert len(seen) == len(x)*(len(x)-1)//2
assert deriv == dot(dp, x) and 0 < mass <= 1 and deriv**2 <= mass*gradcost
assert variance <= cost <= 4*variance
print("rectangles", rects, "ordered pairs", len(seen), "derivative", deriv,
      "weight/variance", f"{float(cost/variance):.6f}")

# Haar on S^3 has radial probability 2 sin(theta)^2 dtheta/pi.
# a and b are sums of real exponentials along an axis. This is a local
# positive-amplitude calculation, not a finite-lattice quadrature.
def radial(terms, z):
    a, ap, app = [sum(c * r**k * exp(r*z) for c, r in terms) for k in range(3)]
    lap = 2*((1-z*z)*(ap*ap+a*app)-3*z*a*ap)/a**2
    return a, ap/a, lap

def check(n):
    lhs = rhs = mean = A = B = I = drop = 0.
    for i in range(1, n+1):
        th = i*pi/(n+1)
        z, w = cos(th), 2*sin(th)**2/(n+1)
        a, u, F1 = radial([(1., 3.), (.1, -1.)], z)
        b, v, F2 = radial([(.2, .5), (2., -2.)], z)
        lhs += w*a*b*(1-z*z)*(u-v)**2
        rhs += w*a*b*(F1+F2)/2
        drop += w*a*b*F1
        mean += w*a*a*F1
        A += w*a*a
        B += w*b*b
        I += w*a*b
    assert abs(lhs-rhs) < 1e-10 and abs(mean) < 1e-10
    assert abs(lhs-drop) > 1 and I*I < A*B
    return lhs, log(sqrt(A*B)/I)

for r, s in zip(check(64), check(128)):
    assert abs(r-s) < 1e-10
print("Haar gradient, log overlap cost", *(f"{z:.8f}" for z in check(128)))

# A fair two-state chain has disagreeing conditionally iid neighbors with
# probability (1-r*r)/2. Its observed increment reads either zero or ±2.
for m in (64, 4096):
    L = m*m
    b = m//2
    def linear(E):
        r = exp(-E/m)
        delta = -expm1(-2*E/m)
        summed = sum(r*delta*exp(-2*E*t/m) for t in range(b))
        exact = -r*expm1(-E)
        assert abs(summed-exact) < 1e-12
        return summed
    fast, soft = linear(1.), linear(2*pi/L)
    d = -expm1(-2/(m*L**2))
    R = 1+log(2/sqrt(d))
    early = L**-8
    late = exp(-16*log(L)/L**2)
    assert fast > .6 and soft < 2*pi/L and late > .99
    assert early*late > exp(-16*log(L))*L**7
    print("m", m, "linear fast/soft", f"{fast:.6g}", f"{soft:.6g}",
          "rare-bit R", f"{R:.5f}", "hidden return", f"{late:.8f}")

# MC35 filtering algebra on a synthetic spectrum, including a weak slow mode.
for m in (16, 256):
    spec = [(1e-8, .01), (.4, .65), (.3, 4.)]
    def c(j):
        return sum(a*exp(-(4+2*j/m)*E)*(-expm1(-E))**2 for a, E in spec)
    q = c(0)
    for j in (0, m, 17*m, 220*m):
        loss = c(j)-c(j+1)
        assert c(j) >= q**(1+j/(2*m))
        assert 0 < loss/c(j) <= 1-q**(1/(2*m))
        assert loss*m*(1+j/m)**3 < 1
print("filtered Jensen and increment bounds OK")
