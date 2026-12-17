"""CR41. Rational powers and deterministic dyadic seam stress cases. No field data."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import lcm


def costs(a, *, use_short_score=False, absolute_prefix=False):
    # All variables are powers of m. Take extrema at break points of affine pieces.
    H, u, R = 3-2*a, a/2, 3*a/4
    d, L, S, h = (Q(n,37) for n in (9,20,22,11))
    G = max(R/2, 2*R-a)
    b, B = Q(26,37)-a, Q(34,37)-a
    power = {}
    def record(name, *values):
        power[name] = max(power.get(name, Q(-100)), *values)
    mass, largest = Q(-100), Q(-100)
    for s in [Q(0), 2*d, S, Q(32,37), Q(1)]:
        ell = min(L,d+s/2)
        g = max(s/2, 2*s-Q(48,37))
        record("near",H+g+ell-s-a)
        record("third",H-2+u+g-s/2+3*ell/4+max(Q(0),ell-s)/2)
        mass, largest = max(mass,ell-s), max(largest,3*ell-s,2*ell)
        if s>=S:
            record("deletion",H+g-s-ell)
        if s<=S:
            record("sweep",H+s-ell-a)
            record("phase",H-2+u+s-ell+max(0,2*s-a))
            if use_short_score:
                record("old_small_core",H+s-3*ell)
    record("contraction",H+mass-a,H-2+(mass+largest)/2)
    record("outer",H-a,H-2+3*S/2)
    record("prefix",H+S-2*a,H+u-2+5*S/4-a)
    if absolute_prefix:
        # absolute prefix cost when r and s both have power S
        record("absolute_prefix",H+S-a)
    record("signed",H-Q(6,7),H-a,1-a,1+R-2*a,3-3*a)
    record("box_square",max(1,b+1+R,2*b+1+2*R,b+Q(1,2)+2*R)-2*a,
           2*b+2*R-a,2*b+2*max(0,R+G-a))
    record("row_square",1+max(1-2*a,B+Q(1,2)-2*a,2*B-a,2*B+max(-1,2*G-2*a)))
    record("correction",2-2*a,R-1-a,Q(3,2)-2*a,-Q(1,2)-a)
    record("box_residual",2+b-a-L,2-2*a+max(0,b+L),b+5*L/4-u)
    record("row_residual",Q(3,2)+B-a-h,Q(3,2)+h-2*a,3*h/2-u)
    return power


lo, hi, step = Q(40,37), Q(11,10), Q(1,1000)
for a in (lo, lo+step, hi):
    powers = costs(a)
    assert all(type(v) is Q for v in powers.values())
    worst = max(powers.values())
    print("a",a,"largest exponent",worst,"at",",".join(k for k,v in powers.items() if v==worst))
    assert worst < 0 or (a==lo and worst==0)
    if a==lo:
        print("third, sweep, phase, outer, prefix, row residual",
              *(powers[k] for k in ("third","sweep","phase","outer","prefix","row_residual")))
        assert powers["third"] == -Q(1,74)
for k,v in costs(lo+step,use_short_score=True,absolute_prefix=True).items():
    if k in ("old_small_core","absolute_prefix"):
        print("adverse",k,v)
        assert v>0
assert 4-Q(37,10)*(lo-step)>0

# Actual bit paths relative to one low corner. Use the first common dyadic
# cell of each vertex and its four forward neighbours. Shell norm is l-infinity.
def common_side(z, shift):
    return 1 << max(((v+shift)^(v+shift+1)).bit_length() for v in z)


def test_geometry(r,s):
    # The first two axes support a square sweep through the center.
    shift = (32*r)//3
    hist = Counter()
    total_weight = 0
    for z in product(range(-r,r+1),repeat=4):
        if 2*max(map(abs,z))<=r:
            continue
        t = common_side(z,shift)
        assert t<=8*r
        total_weight += t*t
        for i,j in product(range(s),repeat=2):
            dist = max(abs(z[0]-i),abs(z[1]-j),abs(z[2]),abs(z[3]))
            hist[dist+1] += t*t
    scale = lcm(*hist)**3
    cost = Q(sum(n*(scale//(h**3)) for h,n in hist.items()),scale)
    target = min(r**4,s*s*r*r)
    # For a fixed sweep point and v <= 1 + dist < 2v, a t seam
    # requires a crossing of some coordinate boundary of spacing t/2.
    # At most 4(8v/t + 1)(4v)^3 sites, with kernel at most v^-3.
    assert s<=2*r
    majorant = sum(256*(8*v*t+t*t)
                   for v in [1<<k for k in range((3*r+1).bit_length())]
                   for t in [1<<k for k in range(1,(8*r).bit_length())])
    assert cost<=s*s*majorant
    assert cost < total_weight*s*s
    print("r,s",r,s,"ceiling of weighted sum / target",-(-cost//target),
          "kernel replaced by 1",total_weight*s*s//target)


for r,s in ((2,4),(4,2),(4,4),(8,4),(8,8)):
    test_geometry(r,s)
