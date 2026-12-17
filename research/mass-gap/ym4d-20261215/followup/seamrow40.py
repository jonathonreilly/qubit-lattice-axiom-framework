"""SP40+ power check, exact rational exponents. No Wilson simulation."""
from fractions import Fraction as Q


def ledger(a, d=Q(3, 8), *, os40=True, high=False):
    H, R, L = 3-2*a, 7*a/10, Q(5, 8)
    u, h, j = a/2, Q(1, 4), Q(7, 16)
    B = Q(7, 8)-a
    b = B if high else Q(13, 20)-a
    G = max(R/2, 2*R-a)
    # Annulus, shell floor, and dyadic-cutoff errors for V.
    def exterior(length):
        if os40:
            return max(a-2*R, -a/2, -length)
        return max(-a/3, -length)
    return {
        "7": H+max(max(d, L/2, L+b+a-1)-a, -2+max(2*d, d/2+L)),
        "8": H-2+u+max(5*d/4, 3*L/4+b+a-Q(1,2)),
        "9": H+exterior(L)+max(-L/2, b+a-1),
        "10": H+max(-2*d, L+exterior(L)-a),
        "11": H-2+u+max(0,L+exterior(L))+max(0,2*L-a),
        "suffix": H+max(-Q(3,4),-a,-1),
        "direct": max(1-a,1+R-2*a,3-3*a),
        "box_div_sq": max(1-2*a, b+1+2*R-2*a, 2*B+2*R-a, 2*B+2*max(0,R+G-a)),
        "row_div_sq": 1+max(1-2*a, B+Q(1,2)-2*a, 2*B-a, 2*B+max(-1,2*G-2*a)),
        "deriv": max(2-2*a,R-1-a,Q(3,2)-2*a,-Q(1,2)-a),
        "box_V": 2+b-a+max(exterior(j),j-a),
        "box_U": max(2-2*a+max(0,b+j),5*j/4-u),
        "row_V": Q(3,2)+B-a+max(exterior(h),h-a),
        "row_U": max(Q(3,2)+h-2*a,3*h/2-u),
    }


lo, hi = Q(9, 8), Q(8, 7)
eps = Q(1, 1000)
for a in (lo, lo+eps, hi):
    costs = ledger(a)
    top = max(costs.values())
    print(a, "largest relative exponent", top,
          "at", ",".join(k for k, v in costs.items() if v == top))
    assert top <= 0 and (a == lo or top < 0)
    if a == lo:
        print("bulk", *(costs[k] for k in ("7", "8", "9", "10", "11")))
        print("row", *(costs[k] for k in ("row_div_sq","row_V","row_U")))
# The two opposing d terms give necessary constraints on any choice
# of the exponent if the same upper bounds are used.
for a in (lo-eps,lo,lo+eps):
    assert ((3-2*a)/2 < 3*a-3) == (a > lo)
    assert max(ledger(a,d=a/3).values()) >= 0 or a > lo
assert ledger(lo+eps,os40=False)["9"] > 0
assert ledger(lo+eps,high=True)["box_div_sq"] > 0
a = lo+eps
old_row = Q(3,2)-a+max(Q(13,20)-a+Q(6,53),Q(7,8)-a-Q(6,53))
assert old_row > 0
print("Above the endpoint the old shell floor, high-moment mixed term and old row split each fail.")
