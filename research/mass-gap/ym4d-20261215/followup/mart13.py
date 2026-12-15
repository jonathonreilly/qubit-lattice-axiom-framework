"""Exact finite checks for mart13.md, standard library only."""
from fractions import Fraction as Q
from itertools import product


def reversible(weights, marks, b):
    I = range(len(weights))
    w = [sum(row) for row in weights]
    p = [[Q(a,s) for a in row] for row,s in zip(weights,w)]
    mu = [Q(s,sum(w)) for s in w]
    assert all(mu[i]*p[i][j] == mu[j]*p[j][i] for i,j in product(I,repeat=2))
    f = marks
    g = [sum(a*t for a,t in zip(f,row)) for row in p]
    B = [Q(0)]*4
    for z in product(I, repeat=b+1):
        prob = mu[z[0]]
        forward, backward = 0, 0
        for i,j in zip(z,z[1:]):
            prob *= p[i][j]
            forward += f[j]-g[i]
            backward += f[i]-g[j]
        i, j = z[0], z[-1]
        assert 2*(f[j]-f[i]) == forward-backward+(f[j]-g[j])-(f[i]-g[i])
        for k,v in enumerate((forward, backward, f[j]-f[i], f[z[1]]-f[i])):
            B[k] += prob*v**4
    # Both martingale fourth norms <= 2 sqrt(3b) times step norm.
    assert B[0] == B[1] <= 16*9*b*b*B[3]
    assert B[2] <= 81*9*b*b*B[3]


def irreversible():
    # Uniform clockwise walk on the circle of 2b vertices.
    # The triangle-wave mark has unit step. Halfway displacements violate
    # the p=2 bound on a positive fraction of starting points.
    b = 256
    f = list(range(b))+list(range(b,0,-1))
    assert all(abs(f[i]-f[i-1])==1 for i in range(2*b))
    assert Q(sum((f[i]-f[i-b])**2 for i in range(2*b)),2*b) > (2*16+1)**2


def scales():
    # Exponents of J at m-power zero. B = O(J R), R ~ m^1.5 J^r.
    r, l = -Q(3,4), Q(11,4)
    assert (1+r)+Q(5,2)-l == 0  # continuation
    assert 2-l-r == 0            # leading residual
    others = [1-2*l,2-2*l,4+1+r-3*l]
    assert max(others) < 0
    # Lowering the log power while keeping both nonpositive is impossible
    # within these two estimates, even if r is adjusted.
    assert Q(7,2)+2 == 2*l
    print("threshold beta log power",2*l,"secondary costs",*others)


if __name__ == "__main__":
    for T in ([[8,1,2],[1,2,5],[2,5,7]], [[0,5,0],[5,0,1],[0,1,0]],
              [[1,0,0],[0,2,0],[0,0,3]]):
        for b in (1,3,5):
            reversible(T,[3,-4,8],b)
    irreversible()
    scales()
    print("9 reversible cases and the irreversible triangle-wave control passed")
