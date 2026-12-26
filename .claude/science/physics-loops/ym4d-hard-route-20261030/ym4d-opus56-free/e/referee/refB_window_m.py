# smallest m from which the constant m^2/4.4 of the last row of the table in 2.2 really gives -log B <= 1/91,
# from the tool's own scalar inequality  V0 A_m^2 + S <= C x d S + (C/2)(1-V0),  C x d = 1.
from math import sqrt, log1p
def V0(m, g):
    C = g*m*m; d = (-1+sqrt(1+4/C))/2
    a0, a1 = 0.0, 1.0
    for _ in range(m-1): a0, a1 = a1, 2*(1+d)*a1 - a0
    return (C/2)/(a1*a1 + C/2)
for inv in (4.4, 4.5, 4.6, 4.7, 4.8, 5.0):
    ok = [m for m in range(5, 400) if -log1p(-V0(m, 1/inv)) <= 1/91]
    bad = [m for m in range(5, 400) if m not in ok]
    print("C = m^2/%.1f : passes for all m >= %d (last failure m = %s); m = 11: 1/%.2f ; wD >= %.3f"
          % (inv, (max(bad)+1) if bad else 5, max(bad) if bad else None, -1/log1p(-V0(11, 1/inv)), 4*sqrt(2*inv)))
