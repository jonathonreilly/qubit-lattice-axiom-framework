"""TB41. Exact power accounting for the Wilson cell and the one-row defect."""
from fractions import Fraction as F


def costs(p):
    j, u, R = F(2, 5), p/2, 2*p/3
    b = max(F(1, 2), 2-p)-p
    full = (1-2*p, b+1+2*R-2*p, 2*b+2*R-p, 2*b+2*max(0, 3*R/2-p))
    derivative = (2-2*p, R-1-p)
    exterior = tuple(2+b-p+x for x in (-j, -p/3, j-p))
    third = (5*j/4-p/2, 2+j-2*p)
    # all row costs put on squared, summed scale
    row = (2*b, 1+2*b+u-2*p, 1+2*b-p, 2-2*p,
           1+2*(1+b-p))
    return tuple(map(max, (full, derivative, exterior, third, row)))


if __name__ == "__main__":
    for p in [F(7, 6), F(6, 5), F(121, 100), F(7, 5)]:
        c = costs(p)
        print(p, *c)
        assert (max(c) < 0) == (p > F(6, 5))
    p = F(6, 5)
    b = 2-2*p
    crude_row = 1+2*b
    crude_residual = 2+F(3, 2)*F(2, 5)-2*p
    assert crude_row > 0 and crude_residual > 0
    print("crude summed row and pointwise residual", crude_row, crude_residual)
