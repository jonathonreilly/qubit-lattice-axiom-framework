"""MP45. Exact finite controls on geometry and ordered differentiation."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict


def grouping(M):
    leaves = [(0, 0, 0, 0), (1, 0, 0, 0), (M-1, M//2, M//2, 1),
              (M, M, M, M), (M, 0, 0, 0)]
    by_residue = {}
    coarse_mixing = defaultdict(set)
    for d in product(range(M), repeat=4):
        s = 2*M
        while s >= 2:
            occurrences = defaultdict(list)
            for x in leaves:
                parent = tuple(a - (a+b) % s for a, b in zip(x, d))
                child = tuple(int(a-b >= s//2) for a, b in zip(x, parent))
                cur = list(parent)
                for axis, step in enumerate(child):
                    if step:
                        for _ in range(s//2):
                            assert all((cur[i]+d[i]) % (s//2) == 0
                                       for i in range(4) if i != axis)
                            occurrences[parent, child, axis, tuple(cur)].append(x)
                            cur[axis] += 1
            shape = tuple(sorted((k, tuple(v)) for k, v in occurrences.items()))
            residue = tuple(t % s for t in d)
            assert by_residue.setdefault((s, residue), shape) == shape
            if s == 2:
                coarse_mixing[tuple(t % (s//2) for t in d)].add(shape)
            s //= 2
    different = max(map(len, coarse_mixing.values()))
    assert different > 1
    print("shift classes:", len(by_residue), "distinct shapes mixed mod 1:", different)


def transverse(h):
    rows = []
    for s in (1, 2, 4, 8):
        side = h//s
        assert h == side*s
        # Condition on a fixed first shift and the second in the same
        # residue class. Translation makes their difference uniform here.
        total = F()
        for z in product(range(side), repeat=3):
            radius = max(min(t, side-t) for t in z)
            total += F(h, 1+s*radius)
        avg = total/side**3
        assert avg <= 30 + F(s**3, h**2)
        rows.append(avg)
    assert rows[0] < h
    print("parallel majorant, h =", h, "independent:", rows[0],
          "mod 8:", rows[-1], "same shift:", h)


def ordered():
    import sympy as sp
    u, v = sp.symbols("u v")
    I = sp.eye(3)
    X = sp.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
    Y = sp.Matrix([[0,0,0],[0,0,-1],[0,1,0]])
    A = (I+u*X)*(I-u*X).inv()
    B = (I+v*Y)*(I-v*Y).inv()
    word = A.T * B * A
    origin = {u: 0, v: 0}
    exact = word.diff(u, v).subs(origin)
    ordered_pair = -4*X*Y + 4*Y*X
    assert exact == ordered_pair != sp.zeros(3)
    # Combining opposite visits to A before differentiating gives zero.
    assert B.diff(u, v) != exact
    # A single-link Hessian is also needed when summing two same-slot hits.
    assert word.diff(u, 2).subs(origin) == sp.zeros(3)
    assert A.diff(u, 2).subs(origin) == 4*X**2 != sp.zeros(3)
    print("ordered mixed derivative:", exact.tolist())


def costs():
    # Affine in delta. Extract the intercept and slope by exact differences.
    def at(d):
        p, b, ell = F(13,12)-d, F(5,6)-d/4, F(11,12)
        n = p-b
        return (2*(p-ell)+n+b/2-1+d/4,
                2*n+ell-b/2-1+d/4, 4*n-1, 3*n-1, 2*n-b/2)
    intercept = at(F(0))
    slope = tuple(a-b for a,b in zip(at(F(1)), intercept))
    assert intercept == (0, 0, 0, -F(1,4), F(1,12))
    assert slope == (-F(21,8), -F(9,8), -3, -F(9,4), -F(11,8))
    assert at(F(1,100))[-1] > 0
    print("return, strip, local, adverse shift powers:", *intercept)
    print("slopes:", *slope)


if __name__ == "__main__":
    grouping(4)
    transverse(16)
    transverse(32)
    ordered()
    costs()
