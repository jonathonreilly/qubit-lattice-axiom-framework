"""Check the shell envelope and all repeated Ward exponents. Standard library."""
from fractions import Fraction as Q


def powers(e):
    r, L = Q(17,13), Q(22,13)+e
    D, T = -e/2, 3+e/2-L
    # T+(N-1)*D < T-2 for N>1+4/e.
    return {
        "missing S and outer derivative S": 3-L-T,
        "missing M": Q(22,17)*r-L-D,
        "outer derivative M": r-L-D,
        "packet": 2+12*(1-r),
        "real parts and first cross": 3-2*L,
        "local and frame": max(1-L,3-2*L),
        "singleton residual": T+max(-r,-L),
        "cube": T+r-2*L,
        "terminal": T-2,
        "singleton derivative M": 2*r-1-L,
        "singleton derivative S": 2+2*r-2*L-T,
        "packet singleton": T-2,
        "frame 1": 2+r-2*L,
        "frame 2+": 2+2*r-3*L,
        "same-color": T-L,
        "interior derivative": 3+4*r/3-3*L
    }


def envelope(t):
    # Powers of R at scales s=R^x, t_resolution=R^y <= s.
    balance = 1/t
    peak = 2-balance
    assert peak == 1 + (t-1)*balance
    for i in range(103):
        for j in range(i+1):
            x, y = Q(i,102), Q(j,102)
            # s >= t_resolution
            assert min(2-(x+y)/2, 1-x/4+(t-Q(3,4))*y) <= peak
            # d >= actual side, d=R^x, side=R^y
            assert min(2-x, 1+(t-1)*y) <= peak
    return peak


if __name__ == "__main__":
    assert envelope(Q(3,2)) == Q(4,3)
    assert envelope(Q(17,12)) == Q(22,17)
    assert envelope(Q(4,3)) == Q(5,4)
    for k,v in powers(Q(0)).items():
        print(k,v)
    # Each expression plus e/2 is convex, so check both endpoints.
    for e in (Q(0), Q(1,14)):
        assert max(powers(e).values()) == -e/2
    assert Q(4,3)*Q(17,13)-Q(22,13) > 0  # old row bound fails
    print("two norm envelopes, all exponent endpoints and old bound tested")
