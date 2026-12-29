"""Exact probability checks for RS269. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product


def require(condition, name):
    if not condition:
        raise AssertionError(name)


def total_variation(P, Q):
    return sum(abs(x-y) for x, y in zip(P, Q)) / 2


def posterior_variance(P, Q, p):
    # Directly tabulate the posterior expectation of the binary label.
    result = F(0)
    for x, y in zip(P, Q):
        mass = p*x + (1-p)*y
        if mass:
            posterior = p*x/mass
            result += mass*(posterior-p)**2
    return result / (p*(1-p))


def overlap(P, Q, p):
    return sum(x*y/(p*x+(1-p)*y) for x, y in zip(P, Q) if x+y)


def distributions(n):
    for a in range(n+1):
        for b in range(n-a+1):
            yield F(a,n), F(b,n), F(n-a-b,n)


def binary_checks():
    delta = F(1, 4)
    priors = [F(1,500), F(1,10), F(1,4), F(1,2), F(4,5), F(97,100)]
    tested = 0
    for P, Q in combinations(distributions(4), 2):
        diameter = total_variation(P, Q)
        require(posterior_variance(P,Q,F(1,2)) >= diameter**2,
                "binary lower at fair prior")
        for p in priors:
            value = posterior_variance(P, Q, p)
            require(value == 1 - overlap(P, Q, p), "overlap identity")
            require(value <= diameter, "diameter upper")
            clipped = min(1-delta, max(p, delta))
            actual = posterior_variance(P, Q, clipped)
            require(actual >= (1-delta)*value, "trimmed prior")
            if p < delta:
                require(actual >= (1-delta)/(1-p)*value, "left trim factor")
            if p > 1-delta:
                require(actual >= (1-delta)/p*value, "right trim factor")
            tested += 1
    return tested


def many_labels():
    # A binary observation has a one-dimensional centered test space.
    # Evaluate its conditional-mean fraction for all these priors directly.
    x = (F(1,5), F(1,2), F(4,5))
    values = []
    for weights in distributions(12):
        t = sum(p*v for p, v in zip(weights, x))
        explained = sum(p*(v-t)**2 for p, v in zip(weights, x))
        values.append(explained/(t*(1-t)))
    binary = posterior_variance((x[0], 1-x[0]), (x[2], 1-x[2]), F(1,2))
    require(max(values) == binary == F(9,25), "binary extremum")
    require(min(values) == 0, "point-prior negative control")
    # Verify interval-center reduction for heterogeneous within-label spreads.
    centers, spreads = (1, 4, -1, 6), (2, 1, 3, 4)
    r = max(F(abs(centers[i]-centers[j]), spreads[i]+spreads[j])
            for i, j in combinations(range(4),2))
    lower = max(c-r*s for c,s in zip(centers, spreads))
    upper = min(c+r*s for c,s in zip(centers, spreads))
    require(lower == upper, "sharp common interval")
    require(max(c-r*s/2 for c,s in zip(centers,spreads)) >
            min(c+r*s/2 for c,s in zip(centers,spreads)),
            "shortened radii must fail")
    for counts in product(range(1,4), repeat=4):
        weights = [F(n, sum(counts)) for n in counts]
        mean = sum(p*c for p,c in zip(weights,centers))
        between = sum(p*(c-mean)**2 for p,c in zip(weights,centers))
        within = sum(p*s*s for p,s in zip(weights,spreads))
        require(between <= r*r*within, "four-part mixture")


def sharpness():
    for u in [F(1,11), F(2,5), F(5,6)]:
        erasure = ((u, 0, 1-u), (0, u, 1-u))
        flip = (((1+u)/2, (1-u)/2), ((1-u)/2, (1+u)/2))
        require(total_variation(*erasure) == total_variation(*flip) == u,
                "same diameter")
        for p in [F(1,2), F(5,7), F(1,1000)]:
            r = 2*p-1
            require(posterior_variance(*erasure,p) == u, "upper endpoint")
            require(posterior_variance(*flip,p) == u*u*(1-r*r)/(1-u*u*r*r),
                    "symmetric sign flip")
        require(posterior_variance(*flip,F(1,2)) == u*u < u, "lower endpoint")
    for n in [4, 12, 32, 100]:
        # epsilon*(1-epsilon) has rational square root on this sequence.
        eps = F(1, n*n+1)
        root = n*eps
        x = F(1,2)
        p = root/(x+root)
        P, Q, Q1 = (x, 1-x), (F(0), F(1)), (eps, 1-eps)
        optimum = posterior_variance(P,Q1,p)
        require(optimum == x-root, "square-root loss")
        require(x-optimum > n*eps/2, "loss cannot have fixed linear constant")
        for competitor in [p/2, (1+p)/2, F(1,10), F(1,2)]:
            require(posterior_variance(P,Q1,competitor) <= optimum,
                    "asymmetric optimum")
        # A fixed original prior may be much rarer than the TV perturbation.
        P = (F(1), F(0))
        prior = eps**2
        require(posterior_variance(P,Q,prior) == 1, "exact rare label")
        require(total_variation(Q,Q1) == eps and
                posterior_variance(P,Q1,prior) < eps,
                "fixed-prior stability must fail")


if __name__ == "__main__":
    count = binary_checks()
    many_labels()
    sharpness()
    print("RS269 exact controls passed", count, "binary kernel/weight cases")
