"""AF41R exact costs. All exponents are bounds on proof terms, not fits."""
from fractions import Fraction as F

p = F(40, 37)
lam_to_side = 1/p
L = F(9, 10)
r0 = F(17, 20)
eps = F(7, 100)
assert F(101, 100)-p <= -F(71, 1000) < -eps
assert 16*eps > 1 and 30*eps > 2
assert F(1002, 1000) < F(1005, 1000) < F(101, 100)
assert F(6, 5)*L < p

# Here the exponents use M as base.
small = (2*r0-7*p/4, 2*r0+1-5*p/2)
tail = (1-2*L, 1-7*p/4, 2-5*p/2)
assert max(small) == F(-1, 370)
assert max(tail) == F(-26, 37) < F(-7, 10)
assert max(2*F(43, 50)-7*p/4, 2*F(43, 50)+1-5*p/2) > 0
print("M powers: small-ball and tail maxima", max(small), max(tail))

# Use lambda as base for the proof at lambda <= M^(6/5).
R, d, u, j = F(2, 3), F(3, 5), F(1, 2), F(1, 3)
assert 0 < j < u < d < R < F(5, 6)*L
def costs(m):
    a2 = max(m/2, 2*m-F(6, 5))
    B = max(d/2, d+m-1)-1
    b = max(d/2, d+m-F(6, 5))-1
    prices = {
        "large telescope": 2*(1-L)*m + a2 - 1,
        "short telescope sqrt": 2*m - 1 - 3*d/2,
        "short telescope linear": 3*m - F(11, 5) - d,
        "product correction": max(2*m-2, F(-1)),
        "curl": B + max(F(0), 3*R/2-1),
        "face": B+R-F(1, 2),
        "gradient suffix": R + d/2-1,
        "gradient inner": 3*R/2+B-1,
        "exterior": 2*m+b-F(4, 3),
        "third divergence": u+5*j/4-1,
        "third residual": 2*m+B+j-2,
        "third derivative": 2*m-2,
    }
    return B, b, prices

B, b, proof = costs(lam_to_side)
assert (B, b) == (F(-19, 40), F(-27, 40))
assert proof["gradient suffix"] == F(-1, 30)
assert proof["third divergence"] == F(-1, 12)
assert max(proof.values()) == F(-1, 40)
for m in (F(5, 6), F(11, 12), lam_to_side):
    assert all(isinstance(q, F) and q < 0 for q in costs(m)[2].values())
print("lambda powers: high and second moment", B, b)
for term, exponent in proof.items():
    print(term, exponent)

# Wrong replacements: a full path gradient, a high moment in the large
# telescope, or a bound by the number of sites in the third path sum.
full_path = R+lam_to_side/2-1
high = 2*(1-L)*lam_to_side + max(lam_to_side/2, 2*lam_to_side-1)-1
uncounted = 2*lam_to_side+j-2
assert min(full_path, high, uncounted) > 0
assert 4*lam_to_side-F(37, 10) == 0
print("adverse substitutions", full_path, high, uncounted)
print("CR41 external fixed-tree price at endpoint", 4*lam_to_side-F(37, 10))
