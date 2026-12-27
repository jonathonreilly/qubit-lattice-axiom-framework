"""PS221a/b finite self-checks. Python standard library, assertions enabled."""
from fractions import Fraction as Q
from itertools import product


def eps(i, j, k):
    return (i-j)*(j-k)*(k-i)//2


# Sum elementary cross-product contractions against a diagonal in color.
for a in range(3):
    assert all(eps(a, q, q) == eps(a, a, q) == eps(a, q, a) == 0
               for q in range(3))
    # Removing the output restriction permits a nonzero contraction.
    assert any(eps(a, q, r) for q,r in product(range(3), repeat=2))
    for t in range(3):
        remaining = [(a, 0), (t, 1), (t, 1)]
        for j, (color, site) in enumerate(remaining):
            if any(eps(a, color, r) for r in range(3)):
                assert site == 1
                assert sorted(v for i, (_,v) in enumerate(remaining) if i != j) == [0, 1]

# Evaluate the recurrences without replacing an exponent by its limit.
d = Q(9,2)
for expected in (Q(27,4), 8):
    d = min(8, 3+min(5, (4+d)/2, 5*d/6))
    assert d == expected
d = Q(4)
for expected in (Q(16,3), Q(58,9), Q(199,27), 8):
    d = min(8, 2+5*d/6)
    assert d == expected

# Mixed remainder is admissible at the claimed distances.
for R in (8, 27, 128):
    for t in range(4, R+1):
        assert Q(1,R**7*(1+t)**2) <= Q(1,t**4*R**4)
    assert Q(1,R**7) > Q(1,R**8)  # Removing spatial separation loses this power.
print("PS221a/b: color exclusion, moment recurrences and mixed remainder passed")
