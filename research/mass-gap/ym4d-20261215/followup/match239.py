"""Finite rational controls for MC239. The spectral limit is not a numerical test."""
from fractions import Fraction as F
from itertools import product

for d in range(1, 9):
    for eta in (F(1, 4), F(1, 1000000)):
        p = [1-eta]+[eta/d]*d
        for r in [F(1,2), F(999,1000)]:
            for n in [1,3,7]:
                K = [[r**n*(i == j)+(1-r**n)*p[j] for j in range(d+1)]
                     for i in range(d+1)]
                assert all(sum(row)==1 for row in K)
                sup = 0
                for event in product((0,1), repeat=d+1):
                    I = [i for i,x in enumerate(event) if x]
                    if not I:
                        continue
                    mass = sum(p[i] for i in I)
                    joint = sum(p[i]*K[i][j] for i in I for j in I)
                    sup = max(sup, (joint-mass**2)/mass)
                assert sup == (1-eta/d)*r**n
                # An adaptive full prefix removes every direction, even the rarest.
                assert sup > 0 and min(p) == eta/d
                assert sup <= r**n
# Fixed finite prefix before a growing multiplicity versus moving prefix.
for J in range(1, 12):
    def residual(d, j):
        return F(7,8)*int(j<d)
    assert residual(J+5, J) == F(7,8) and residual(J+5, J+5) == 0
print("MC239: rare normalized cuts, fixed and moving prefixes OK")
