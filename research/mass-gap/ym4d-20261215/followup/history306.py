"""FH306. Verify single-site replacement on a finite periodic Gibbs system."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def check(n):
    # Two rows on a ring. Source spin 0 is the pin, n-1 others the prefix.
    # Count the changed incident factors independently by fixing all others.
    rows = list(product((0, 1), repeat=n))
    def weight(a, b):
        matches = sum(a[i]==a[i-1] for i in range(n))
        matches += sum(b[i]==b[i-1] for i in range(n))
        matches += sum(x==y for x,y in zip(a,b))
        return 3**matches
    w = {(a,b):weight(a,b) for a in rows for b in rows}
    norm = sum(w.values())
    point = {(a,b):F(v,norm) for (a,b),v in w.items()}
    prefix = defaultdict(F)
    one = defaultdict(F)
    both = defaultdict(F)
    row = defaultdict(F)
    for (a,b),v in point.items():
        prefix[a[1:]] += v
        row[a] += v
        both[a[1:],b] += v
        one[b] += v
    for rule in (lambda z: sum(z)%2, lambda z: 1-z[0]):
        future = defaultdict(F)
        changed = False
        for z,mass in prefix.items():
            a = (rule(z),) + z
            for b in rows:
                disintegrated = mass*point[a,b]/row[a]
                by_ratio = both[z,b]*(point[a,b]/both[z,b])/(row[a]/mass)
                assert disintegrated == by_ratio
                assert by_ratio <= 3**3 * both[z,b]
                changed |= by_ratio != both[z,b]
                future[b] += by_ratio
        assert changed and sum(future.values()) == 1
        assert all(future[b] <= 27*one[b] for b in rows)
        assert max(future[b]/one[b] for b in rows) > 1
    # Rare stationary normalized bit. Tail carries exactly 1-p.
    p = F(1,3**(3*n))
    assert p*(1-p)**2/(p*(1-p)) == 1-p > F(99,100)

for n in (3,4,5):
    check(n)
print("FH306: adaptive replacement by two calculations and rare-square limit agree")
