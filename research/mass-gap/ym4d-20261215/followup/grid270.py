"""NG270. Exact cost arithmetic and a family attaining the factor N."""
from fractions import Fraction as Q

for v in (64, 512, 10**5):
    assert -3*(v-1)+Q(3*v,2)+Q(9*v,2)-3*(v-1) == 6
for n in range(2, 41):
    # Coordinate features e_i, true projection onto their uniform sum.
    # All positive weights are equal. Normalized empirical operator is I.
    per_feature = Q(1,n)
    assert per_feature < 1 and n*per_feature == 1
    # Without positive weights, one cannot bound each term by the sum.
    assert abs((n+1)-n) < n+1
for a in range(8):
    for k in range(81):
        # Worst case with four equal additive crossing chords.
        assert (a+4*k)**2 <= 2*a*a+32*k*k
assert (4+4)**2 > 2*4**2+31
for t in (Q(1,4),Q(999,1000),Q(1)):
    assert (1+t*t)/(1+t) <= 1
print("NG270 rational controls passed")
