"""Exact controls for ED299. No Wilson mixing assertion."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import defaultdict

# S^3 quaternion pair. a^2=1-|u_vec|^2 |v_vec|^2 (1-cos^2 angle).
# |u_vec|^2 is beta(3/2,1/2); cos angle uniform on [-1,1].
def sphere_moment(k):
    x = F(1)
    for i in range(k):
        x *= F(3+2*i, 4+2*i)
    return x

def cross_moment(k):
    x = F(1)
    for i in range(k):
        x *= F(2+2*i, 3+2*i)
    return x * sphere_moment(k)**2

first = 1 - cross_moment(1)
second = 1 - 2*cross_moment(1) + cross_moment(2)
assert first == (1 + F(1,2**2))/2
assert second == F(11,24) and first**2 < second < first
print("fundamental multiplier and length-tilted multiplier", first, second/first)

# Exhaustive independent residual sign channel with a rare input.
# Verify the change-of-denominator increment against posterior recomputation.
def test(eps):
    law = defaultdict(F)
    for s, u, v in product([-1,1], repeat=3):
        p = eps if s==1 else 1-eps
        law[s,u,v] = p * (1 + F(2,3)*u*s) * (1 + F(3,5)*v*s)/4
    mean = sum(p*s for (s,u,v),p in law.items())
    full = wrong = prior = increment = F()
    for u in [-1,1]:
        rows = [(s,v,p) for (s,i,v),p in law.items() if i==u]
        r0 = 2*sum(p for s,v,p in rows)
        h0 = 2*sum(p*(s-mean) for s,v,p in rows)
        prior += h0*h0/(2*r0)
        for y in [-1,1]:
            r = 4*sum(p for s,v,p in rows if v==y)
            h = 4*sum(p*(s-mean) for s,v,p in rows if v==y)
            full += h*h/(4*r)
            increment += (h-h0-h0*(r-r0)/r0)**2/(4*r)
            wrong += (h-h0)**2/(4*r)
    assert prior + increment == full < 1-mean**2
    assert prior + wrong != full
    print("prior rare mass, relative prediction", eps, full/(1-mean**2))
for p in (F(1,3),F(1,10**12)):
    test(p)

# Two edge-sharing squares. All prefix sets, all candidate edges.
faces = [frozenset([0,1,2,3]), frozenset([3,4,5,6])]
for order in permutations(range(7)):
    past, total = set(), 0
    for e in order:
        groups = {j:[f for f in faces if f-past == {j}] for j in set(order)-past}
        flat = [f for fs in groups.values() for f in fs]
        assert len(flat) == len(set(flat))
        total += len(groups[e])
        past.add(e)
    assert total == len(faces)
print("all shared-edge disclosure orders verified")

# ED299 §§8-9. Exact surrogate for two differently glued plaquettes.
# The Haar residuals are replaced by independent signs only to check
# sequential normalization, weighting, and quadratic-variation accounting.
from math import prod
def control_density(x, faces, coefficient):
    terms = [F(1)] * len(x)
    for f in faces:
        terms[max(f)] += coefficient * prod(x[i] for i in f)
    return terms

same = [(0,1,2,3)]
geometries = [same+[(2,4,5,6)],same+[(1,4,5,6)]]
total_mass, corrected, uncorrected, increments, diagonal = [F(0)]*5
for x in product([-1,1],repeat=7):
    w = prod(control_density(x,same,F(1,8)))
    r0,r1 = [control_density(x,faces,F(1,9)) for faces in geometries]
    diff = [a-b for a,b in zip(r0,r1)]
    total_mass += w
    corrected += w*prod(r0)/w
    uncorrected += w*prod(r0)
    increments += sum(diff)**2
    diagonal += sum(d*d for d in diff)
assert total_mass == corrected == 2**7
assert uncorrected != corrected
assert increments == diagonal and increments > 0
print("proposal normalization, rejection of unweighted surrogate, martingale variation verified")
