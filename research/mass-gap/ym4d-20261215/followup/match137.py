"""EA137 finite self-tests. Synthetic laws and filter identities only."""
from cmath import exp as cexp
from fractions import Fraction
from itertools import combinations
from math import erf, exp, expm1, fsum, hypot, log, pi, sin, sqrt


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def mass_tests():
    # A grid sum counts pairs at each separation through their multiplicity.
    size = 37
    grid = [(Fraction(1) + Fraction(i, size), 1 / size) for i in range(size)]
    embedded = [(Fraction(1), 1.0)] + [
        (Fraction(1) + Fraction(1, 2**j), j**-2.5) for j in range(1, 19)
    ]

    def q(points, n):
        return fsum(w * v * exp(-float((s - t) * 2**n)**2)
                    for s, w in points for t, v in points)

    for n in range(14):
        direct = q(grid, n)
        counted = (size + 2 * fsum((size - r) * exp(-(2**n * r / size)**2)
                                  for r in range(1, size))) / size**2
        check(abs(direct - counted) < 2e-15, "frequency differences")
        check(direct >= 1 / size - 1e-15, "finite grid diagonal")
        if n == 3:
            wrong = (size + 2 * fsum((size - r) * exp(-2**n * (r / size)**2)
                                     for r in range(1, size))) / size**2
            check(abs(wrong - counted) > 1e-2, "rejected unsquared scale")
    diag = fsum(w*w for _, w in embedded)
    check(abs(q(embedded, 24) - diag) < 2e-15, "isolated diagonal at finite resolution")
    # The continuum uniform law is a triangle integral in the difference variable.
    def continuous(n):
        k = 2**n
        return sqrt(pi) * erf(k) / k + expm1(-k*k) / k**2
    check(continuous(24) < 1e-6 < q(grid, 24), "continuous versus atomic")
    # Test the pointwise kernel, avoiding subtraction of nearly equal Q's.
    count = 0
    for m in range(24):
        for frac in [0.501, 0.65, 0.9, 1.0]:
            d = frac * 2**(-m)
            for n in range(32):
                x = (2**n*d)**2
                change = exp(-x) * (-expm1(-3*x))
                check(0 <= change <= 3 * 4**(-abs(m-n)) + 1e-18, "annular decay")
                if n == m:
                    check(change >= exp(-1) * (1-exp(-0.75)), "annular lower")
                count += 1
    print("annular kernel comparisons", count)
    print("Q24 on uniform continuous law and its 37-point discretization",
          f"{continuous(24):.9g}", f"{q(grid, 24):.9g}")


def six_slot_tests():
    # All adjacency graphs, including ones that no spatial configuration realizes.
    edges = list(combinations(range(6), 2))
    counts = {}
    for mask in range(1 << len(edges)):
        chosen = [edge for bit, edge in enumerate(edges) if mask >> bit & 1]
        if len({v for e in chosen for v in e}) < 6:
            continue
        components = [{i} for i in range(6)]
        forest = []
        for a, b in chosen:
            x, y = (next(block for block in components if i in block) for i in (a, b))
            if x != y:
                x.update(y)
                components.remove(y)
                forest.append((a, b))
        check(len(forest) == 6 - len(components) <= 5, "tree exponents")
        check(all(len(block) >= 2 for block in components), "two second norms per root")
        counts[len(components)] = counts.get(len(components), 0) + 1
    # Independently remove isolated vertices by inclusion-exclusion.
    from math import comb
    exact = sum((-1)**(6-j) * comb(6, j) * 2**comb(j, 2) for j in range(7))
    check(sum(counts.values()) == exact, "all nonsingleton graphs")
    check(counts[3] == 5*3*1, "disjoint matching")
    # Three levels, raising energies one or two. The two-step endpoint hits
    # the forbidden equality b2=2 b1 if the long jump from vacuum is present.
    def lower(v, long_jump):
        return (v[1] + long_jump*v[2], v[2], 0)
    for jump in [0, 1]:
        psi = (0, 1, jump)
        second = lower(lower(psi, jump), jump)
        check((second == (0, 0, 0)) == (jump == 0), "strict transfer edge")
    print("six-slot graphs by component count", sorted(counts.items()))


def filter_tests():
    # Four independent uniform offsets on [-1/4,1/4]. This finite test density
    # has a 4th-power sinc transform and suffices for the displayed M=1 test.
    def phase(t, width, z):
        x = width * z / 4
        return cexp(-1j*t*z) * (sin(x)/x if x else 1.0)**4
    worst = 0.0
    for m in range(12):
        width = 2**m
        for t in [2 * width, 10**5 + width]:
            for n in range(16):
                for sign in [-1, 1]:
                    z = sign * 2**-n
                    # Moving center, then fixed center with double width.
                    for step in [0, width]:
                        value = abs(phase(t + step, 2*width, z) - phase(t, width, z))
                        ratio = value * 2**abs(m-n)
                        worst = max(worst, ratio)
                        # The elementary bounds are 2L|z| from the offset coupling
                        # and 6/(L|z|) by bounding one sinc in each of two terms.
                        check(ratio <= 6 + 1e-8, "band cancellation")
            check(phase(t, width, 0) == phase(t+width, 2*width, 0), "atomic phase")
            check(abs(phase(t, width, 0) + phase(t+width, 2*width, 0)) > 1,
                  "rejected plus sign on atom")
    print("largest dyadically weighted phase difference", f"{worst:.9g}")
    b = 3
    critical = pi/(16*b)
    d0, d1 = 100, 250
    def log_majorant(d, kappa):
        # Compare the exact cosh ratio with its elementary exponential bound.
        return kappa*d + log((exp(critical*d)+exp(-critical*d)) /
                             (exp(2*critical*d)+exp(-2*critical*d)))
    for k, sign in [(critical/2, -1), (2*critical, 1)]:
        check(sign * (log_majorant(d1, k) - log_majorant(d0, k)) > 0,
              "harmonic majorant sensitivity")
    print("harmonic cost distinguishes both degree regimes")


def kinematics_tests():
    count = 0
    for a in [0, 0.5, 3]:
        for p in [-3, 0, 4]:
            for transverse in [0, 1.25]:
                for excess in [0.125, 1, 10]:
                    energy = hypot(2*a, p, transverse) + excess
                    # Solve the squared energy equation with positive r.
                    r = energy/2 * sqrt(1 - (4*a*a + transverse**2)/(energy**2 - p*p))
                    k, l = p/2-r, p/2+r
                    u, v = hypot(a, k, transverse/2), hypot(a, l, transverse/2)
                    check(abs(u+v-energy) < 1e-12 and k/u < l/v, "ordered velocities")
                    if not a and not transverse:
                        check(r > abs(p)/2 and abs(2*r-energy) < 1e-12, "axial light cone")
                    count += 1
    check(2/abs(2) == 3/abs(3), "degenerate divider on light cone boundary")
    print("interior energy-momentum charts", count)


def waiting_tests():
    def i(t):
        return -expm1(-t)/t if t else 1.0
    def gapped(u, v):
        # Factor out the least energy before division to avoid underflow.
        return exp(-v) * (1 + exp(-(2*u+v))) / (1 + exp(-2*u))
    for v in [0.1, 1, 3]:
        ratios = []
        for u in [0, 0.5, 10, 100, 10**5, 10**9]:
            ratios.append(i(2*u+v)/i(2*u))
            check(gapped(u, v) <= exp(-v) + 1e-15, "gapped wait")
        check(all(x < y for x, y in zip(ratios, ratios[1:])), "increasing survival")
        check(ratios[-1] > 1-2e-9 and ratios[0] < ratios[-1], "hidden low energies")
        print("delay", v, "hidden ratios before and after wait",
              f"{ratios[0]:.10f}", f"{ratios[-1]:.10f}")


if __name__ == "__main__":
    mass_tests()
    six_slot_tests()
    filter_tests()
    kinematics_tests()
    waiting_tests()
