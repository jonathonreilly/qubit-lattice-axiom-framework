"""Deterministic checks of the binary entropy step and the partition-ratio control."""
from math import exp, log, log1p, isclose


def entropy(weights):
    return -sum(x * log(x) for x in weights if x > 0)


def binary(p):
    return -p * log(p) - (1 - p) * log1p(-p)


def gain(source, target, p):
    inert = 1 - source - target
    assert min(inert, source, target) >= 0
    return entropy((source * (1-p), target + p*source, inert)) - entropy((source, target, inert))


p = exp(-9)
for w in [1e-5, .1, .5]:
    exact = gain(w, 0, p)
    assert isclose(exact, w * binary(p), rel_tol=1e-9)
    assert exact < binary(p*w)
    bound = p*w*(log(1/p)-5)
    for r in [0, .3, 1]:
        target = r * p*w**2 / log(1/(p*w))
        assert gain(w, target, p) >= bound
    # If the destination is filled, the detector condition cannot be dropped.
    assert gain(w, .5, p) < bound

m = .7
def heat(log_multiplicity, t, L):
    return log_multiplicity + L**3 * log1p(exp(-m*t))


def ratio(log_multiplicity, t, L):
    return (heat(log_multiplicity, t, L) + heat(log_multiplicity, 2*L-t, L)
            - 2 * heat(log_multiplicity, L, L)) / L**3


for t in [1, 4, 12, 30]:
    for log_multiplicity in (0, log(2)):
        assert isclose(ratio(log_multiplicity, t, 120), log1p(exp(-m*t)), rel_tol=1e-10)
assert abs(-log(ratio(0, 30, 120))/30 - m) < 1e-8
print("Entropy gain, failed stronger claims, and exact pressure exponent checked.")
