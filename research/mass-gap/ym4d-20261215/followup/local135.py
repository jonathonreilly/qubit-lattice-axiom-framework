"""LC135: exact finite diagnostics, no Monte Carlo or Wilson asymptotics."""
from fractions import Fraction as Q
from itertools import product


def loss(x, yy):
    return min(x, yy/x) if x > 0 else Q(0)


def clip_slope():
    points = [Q(i, 8) for i in range(13)]
    for x, y, a, b in product(points, repeat=4):
        assert abs(loss(x, y*y)-loss(a, b*b)) <= abs(x-a)+2*abs(y-b)
    assert loss(Q(1,16), Q(1)) == Q(1,16)
    assert Q(1)/Q(1,16) > 1


def moments():
    # Conditional end laws on 5 atoms, cap = the first 4.
    rows = [[Q(x, 20) for x in r] for r in
            ((10, 4, 2, 1, 3), (1, 3, 5, 7, 4), (1, 1, 1, 2, 15))]
    weights = [Q(1,2), Q(1,3), Q(1,6)]
    assert all(sum(r)==1 for r in rows)
    assert sum(weights)==1
    cap = range(4)
    def avg(f):
        return sum(w*f(r) for w, r in zip(weights, rows))
    # Integrate the two independent ends conditional on the hidden state.
    h = [avg(lambda r: r[i]) for i in range(5)]
    pair = [[avg(lambda r: r[i]*r[j]) for j in range(5)] for i in range(5)]
    assert [sum(row) for row in pair]==h
    basis = [[(-1)**((k&i).bit_count()) for k in cap] for i in cap]
    assert all(sum(basis[i][k]*basis[i][l] for i in cap)==4*(k==l)
               for k,l in product(cap, repeat=2))
    m = [sum(h[i]*basis[i][k] for i in cap) for k in cap]
    def cov(k,l):
        return sum(pair[i][j]*basis[i][k]*basis[j][l]
                   for i,j in product(cap, repeat=2))-m[k]*m[l]
    exact, low, repeated, diag = [Q(0)]*4
    for i,p in enumerate(basis):
        x = sum(p[k]*m[k] for k in cap)
        yy = sum(p[k]*cov(k,l)*p[l] for k,l in product(cap, repeat=2))
        assert x==4*h[i] and yy==16*(pair[i][i]-h[i]**2)
        low += loss(x, yy)/4
        exact += h[i]*min(1, pair[i][i]/h[i]**2-1)
        repeated += h[i]*min(1, 1/h[i]-1)
        diag += loss(x,sum(cov(k,k) for k in cap))/4
    assert low==exact and exact < repeated and exact != diag
    tail = h[4]*min(1,pair[4][4]/h[4]**2-1)
    assert 0 <= tail <= h[4]
    def tri(x,y):
        return (x-y)**2/(2*(x+y))
    for i in range(5):
        assert avg(lambda r: tri(r[i],h[i])) <= h[i]
    print("Full and compressed", exact, "duplicated", repeated, "diagonal only", diag)


if __name__ == "__main__":
    clip_slope()
    moments()
