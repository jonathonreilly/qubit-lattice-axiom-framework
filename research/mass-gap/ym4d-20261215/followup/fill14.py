"""Exact exponent and elementary path controls for fill14.md."""
from fractions import Fraction as Q


def costs(l, r, g):
    """l and r are positive powers, the residual gain is m^(-g)."""
    return {
        "linearization and packet frame": 4 - 2*l - r - g,
        "double residual": 4 - l - 2*r - 2*g,
        "real and earlier coefficients": 4 - 3*l,
        "terminal": 4 + 20*(r-l) - l - r,
        "local packet": 2 - l - r,
        "local residual": 4 - l - 4*r,
        "residual frame": 2 - 2*l,
    }


def main():
    # Affine upper bounds on the entire closed interval with slack 2e.
    for e in (Q(0), Q(1,50)):
        l, r, g = Q(4,3)+e, 1+2*e, Q(1,3)
        p = costs(l,r,g)
        p["unfilled later residuals"] = 3 - 2*l - g
        assert max(p.values()) <= -2*e
        assert costs(l,r,g/2)["double residual"] > 0
    # Separate larger-radius variant, affine with slack e.
    l, r = Q(10,7), Q(9,7)
    p = costs(l,r,0)
    p["depth two and later"] = 3+r-3*l
    assert max(p.values()) == 0
    assert 3-2*l > 0
    # Constant weight m^2 on the long packet trunk gives the failed power 3-2l.
    # Instead count monotone path lengths by shells, including both ends.
    for m in (2,4,8,16):
        for end in (m,4*m,32*m):
            path = [(i,i//2,i//4,i//8) for i in range(-end,end+1)]
            h = lambda u: Q(m**5,(m+max(map(abs,u)))**3)
            assert sum(map(h,path)) <= 4*m**3
    print("residual exponents, failed gains and path weights passed")


if __name__ == "__main__":
    main()
