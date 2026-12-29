"""CF258. Exact phase arithmetic, signs and seam controls."""
from itertools import combinations, product
from star258 import D, fixed


def link(v, d):
    return sum(v[:d])


def move(v, i, step, periods):
    return tuple((x+step*(j==i)) % periods[j] for j,x in enumerate(v))


def curl(v, i, j, periods, P):
    return (link(v,i)+link(move(v,i,1,periods),j)
            -link(move(v,j,1,periods),i)-link(v,j)) % P


def audit(P):
    periods = [P,2*P,3*P,4*P]
    coordinates = [(0,1,d-2,d-1) for d in periods]
    for v in product(*coordinates):
        d = fixed(v)
        assert not link(v,d)*periods[d] % P
        assert fixed(move(v,d,1,periods)) == d
        for i,j in combinations(D,2):
            assert curl(v,i,j,periods,P) == 1
            for axis in (i,j):
                other = j if axis == i else i
                w = move(v,other,-1,periods)
                assert curl(v,i,j,periods,P) == curl(w,i,j,periods,P)
    # If the first period is increased by two, the seam flux changes.
    periods[0] += 2
    assert curl((periods[0]-1,0,0,0),0,1,periods,P) != 1


if __name__ == "__main__":
    for P in (48,128,4096):
        audit(P)
    print("CF258 flux, stationarity signs and wrong-period controls passed")
