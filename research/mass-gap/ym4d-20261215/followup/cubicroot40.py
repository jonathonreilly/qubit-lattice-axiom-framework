"""CR40 exponent and adaptive split diagnostics. Standard library, no field data."""
from fractions import Fraction as Q


def prices(a, *, crude_mixed=False, old_split=False, high=False):
    R, u, h, p = 3*a/4, a/2, Q(1,4), Q(9,16)
    G = max(R/2, 2*R-a)
    H, d, L = 3-2*a, Q(3,11), Q(6,11)
    B = Q(10,11)-a
    b = B if high else Q(38,55)-a

    # Compute each side price from its actual (piecewise affine) expression.
    # The critical side powers are slopes changing for ell, g, and ell/s.
    curves = {}
    for s in (Q(0),d,3*d/2,L,Q(48,55),Q(1)):
        ell = min(L, max(s,d if old_split else d+s/3))
        g = max(s/2, 2*s-Q(72,55))
        term = {
            'near': H+g+ell-s-a,
            'div': H-2+u+g-s/2+3*ell/4+max(Q(0),ell-s)/2,
            'mass': ell-s, 'maximum': max(3*ell-s,2*ell),
        }
        if s <= L:
            term.update(residual=H+s-3*ell, phase=H-2+s+max(0,2*s-a))
        if s >= L:
            term.update(tail=H+g-s-ell)
        for key,v in term.items():
            curves[key] = max(curves.get(key,v),v)
    mass, maximum = curves.pop('mass'), curves.pop('maximum')
    curves.update(
        contraction=H+max(mass-a,(mass+maximum)/2-2),
        suffix=H+max(-3*p/2,2*p-2,-a),
        direct=max(1-a,1+R-2*a,3-3*a),
        box_square=max(1,b+1+(2 if crude_mixed else 1)*R,
                       2*b+1+2*R,b+Q(1,2)+2*R)-2*a,
        box_face=2*b+2*R-a, box_curl=2*b+2*max(0,R+G-a),
        row_square=1+max(1-2*a,B+Q(1,2)-2*a,2*B-a,2*B+max(-1,2*G-2*a)),
        correction=max(2-2*a,R-1-a,Q(3,2)-2*a,-Q(1,2)-a),
        box_residual=max(2+b-a-L,2-2*a+max(0,b+L),b+5*L/4-u),
        row_residual=max(Q(3,2)+B-a-h,Q(3,2)+h-2*a,3*h/2-u))
    return curves


lo, hi, increment = Q(12,11), Q(8,7), Q(1,1000)
for a in (lo,lo+increment,hi):
    costs = prices(a)
    assert all(isinstance(v,Q) for v in costs.values())
    top = max(costs.values())
    print(a, "largest cost power", top, "at",
          ",".join(key for key,value in costs.items() if value == top))
    assert top <= 0 and (top < 0 or a == lo)
    if a == lo:
        print("box square, face, curl, residual and row residual",
              *(costs[k] for k in ("box_square","box_face","box_curl","box_residual","row_residual")))
assert prices(lo-increment)["near"] > 0
for key, opts in (("residual",dict(old_split=True)),("box_square",dict(crude_mixed=True)),
                  ("box_face",dict(high=True))):
    value = prices(lo+increment,**opts)[key]
    print(next(iter(opts)),key,value)
    assert value > 0

# Integer side lengths and dyadic rounding, checking both costs on all scales.
for k in (1,2,3,4):
    m = 2**(11*k)
    d = 2**(3*k)
    L = d*d
    worst = Q(0)
    for exponent in range(11*k+1):
        s = 1<<exponent
        ell = min(L,max(s,d*(1<<((exponent+2)//3))))
        assert ell**2 <= 4*d*d*s
        if s <= L:
            worst = max(worst, Q(s,ell**3))
        else:
            assert ell == L
    assert worst == Q(1,d**3) and Q(d,d**3) > worst
    print("m",m,"maximum retained s/ell^3",worst)
