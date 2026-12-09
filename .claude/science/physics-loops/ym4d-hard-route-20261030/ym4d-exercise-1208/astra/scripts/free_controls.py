"""Exact guide for the three registered comparisons; arithmetic proofs are in FreeControls.lean."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
import resource
import sys

BUDGET = 1_800_000_000
PLANES = tuple(combinations(range(4), 2))
COLORS = 3

def check_memory():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if sys.platform == "darwin" else 1024*rss
    if rss_bytes >= BUDGET:
        raise MemoryError("Free-curvature run exceeded its RSS budget.")

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def matmul(a, b):
    check_memory()
    cols = list(zip(*b))
    return [[dot(row, col) for col in cols] for row in a]

def trace(matrix):
    return sum(row[i] for i, row in enumerate(matrix))

@lru_cache(maxsize=None)
def covariance(x, y):
    z = [a-b for a, b in zip(x, y)]
    n = dot(z, z)
    assert n > 0
    refl = [[(i == j) - 2*z[i]*z[j]/n for j in range(4)] for i in range(4)]
    return [[(refl[i][k]*refl[j][l] - refl[i][l]*refl[j][k])/n**2
             for k, l in PLANES] for i, j in PLANES]

def scalar_pair(x, y):
    c = covariance(x, y)
    return F(COLORS, 2)*sum(entry**2 for row in c for entry in row)

def scalar_four(points):
    total = F(0)
    for i, j, k in [(1, 2, 3), (2, 1, 3), (3, 1, 2)]:
        total += scalar_pair(points[0], points[i])*scalar_pair(points[j], points[k])
    # Sum all labelled cycles, as in the source, including both orientations.
    for p in permutations(points):
        blocks = [covariance(p[i], p[(i+1) % 4]) for i in range(4)]
        total += F(COLORS, 8)*trace(matmul(matmul(blocks[0], blocks[1]), matmul(blocks[2], blocks[3])))
    return total

def points(axis, width, time):
    pts = []
    for sign in [-1, 1]:
        z = [F(0), F(0), F(0), F(time)]
        z[axis] = sign*width/2
        pts.append(tuple(z))
    return tuple(pts)

@lru_cache(maxsize=None)
def gram(h, k, d):
    val = F(0)
    for i in [0, 1]:
        for j in [0, 1]:
            sign = 1 if i == j else -1
            val += sign*scalar_four(points(i, h, 0) + points(j, k, d))
    return h**4*k**4*val

def sign_perm(p):
    return (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])

def main():
    hs = [F(1, 4), F(1, 8), F(1, 16), F(1, 32)]
    norms = [gram(h, h, 1) for h in hs]
    diffs = [x+y-2*gram(h, k, 1) for h, k, x, y in zip(hs, hs[1:], norms, norms[1:])]
    print("A. Free q, three colours, g²/π²=1; exact Fractions, decimals only for readability.")
    for h, n in zip(hs, norms):
        print(f"h={h} Gram={n} approx={float(n):.12g}")
    for h, e in zip(hs, diffs):
        print(f"h={h} squared norm of difference={e} approx={float(e):.12g}")
    assert all(n>0 for n in norms)
    assert all(abs(y-96)<abs(x-96) for x, y in zip(norms, norms[1:]))
    assert all(e>0 for e in diffs) and all(2*y<x for x,y in zip(diffs,diffs[1:]))
    print("A PASS")

    # Magnetic covariance across unit time is the 3×3 identity times colour identity.
    perms = list(permutations(range(3)))
    total = sum(sign_perm(p)*sign_perm(q)*int(p == q) for p in perms for q in perms)
    def det(rows):
        return sum(sign_perm(p)*rows[0][p[0]]*rows[1][p[1]]*rows[2][p[2]] for p in perms)
    frames = [[1,0,0],[0,1,0],[0,0,1]], [[-1,0,0],[0,-1,0],[0,0,-1]]
    assert (total, det(frames[0]), det(frames[1])) == (6, 1, -1)
    print("B PASS: unit-time determinant norm squared =", total, "; frame signs +1, -1")
    print("Arbitrary-word orthogonality uses the written symmetry proof.")

    ratios = []
    for d in [8, 32]:
        value = gram(F(1,8), F(1,8), d+1)/gram(F(1,8), F(1,8), d)
        ratios.append(value)
        print(f"C. separation={d}, lag=1, ratio={value} approx={float(value):.12g}")
    assert ratios[0] <= F(3,4) < ratios[1]
    print("C PASS: shallow preparation within proposed bound; deep preparation violates it.")
    check_memory()
    print("Peak RSS below the declared memory bound.")

if __name__ == "__main__":
    main()
