"""Rational budgets for both Ward expansions, plus local grid checks."""
from fractions import Fraction as Q

L,R,S,D,H,W = map(lambda x: Q(x,100), (146,133,17,105,106,104))
gap = R-L
local_costs = {
    "residual": -D, "divergence": -L, "transport derivative": D-2*L,
    "last field": 3*(D-L), "direct insertions": S-L,
}
assert max(local_costs.values()) <= -W
assert 2*(D-L)>-W  # two transports alone insufficient
assert 1-L < -Q(45,100)
assert D < H and 6*S <= W
pair = max(2*(H-R), -W/2)
assert max(S+pair, 2*S+pair, 4*S-L) <= -S/2
assert max(S-Q(45,100),3*S-L) <= -S/2
costs = {
    "stopped": 3-2*L+max(-S/2,gap,-Q(45,100),-S,-L),
    "outer": max(2+12*(1-R),gap),
    "packet": max(1-L,1+R-2*L),
    "smooth 2+": 3-L+gap-S/2-R,
    "terminal": 3-L+19*gap,
    "linearization": 4-2*L-R,
    "two residuals": 4-L-2*R,
    "new real and earlier derivative": 4-3*L,
    "new terminal": 4+20*gap-L-R,
    "new local": max(2-L-R,4-L-4*R),
    "new frame Q": 2-2*L,
    "new frame Y": -S/2+2+1+R-2*L-R,
}
assert max(costs.values()) == -Q(1,200)
assert 3-L-S/2-R > 0  # unfilled first residual
assert costs["new frame Y"]+S/2 > 0
for p in range(1,40):
    offset = sum(2**i for i in range(0,p,2))
    for j in range(1,p+1):
        d = 2**j
        assert d <= 4*(offset%d) <= 3*d
for name,value in {**local_costs,**costs}.items():
    print(name,value)
print("two insufficient estimates, terminal depth and dyadic offsets tested")
