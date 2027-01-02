"""Follow-up D. Compare scalar cumulants on a line, a circle and a tetrahedron."""
from fractions import Fraction as F
from itertools import combinations, permutations
from free_controls import covariance, dot, matmul, trace, scalar_pair, check_memory

def elementary_scalar(x, y):
    z = tuple(a-b for a,b in zip(x,y))
    return 1/dot(z,z)**2

def test_shape(name, xyz, expected=None):
    points = [tuple(map(F, (*v, 0))) for v in xyz]
    for a,b in combinations(points, 2):
        assert scalar_pair(a,b) == 9*elementary_scalar(a,b)**2
    curvature = F(0)
    squares = F(0)
    for p in permutations(points):
        edges = [(p[i],p[(i+1)%4]) for i in range(4)]
        mats = [covariance(a,b) for a,b in edges]
        curvature += F(3,8)*trace(matmul(matmul(*mats[:2]), matmul(*mats[2:])))
        weight = F(1)
        for a,b in edges:
            weight *= elementary_scalar(a,b)
        squares += F(18,8)*weight
    denominator = scalar_pair(*points[:2])*scalar_pair(*points[2:])
    ratios = curvature/denominator, squares/denominator
    print(f"{name}: normalized connected fourth moments {ratios[0]} and {ratios[1]}")
    if expected is None:
        assert ratios[0] == ratios[1]
    else:
        assert ratios == expected

def main():
    test_shape("straight line", [(0,0,0),(1,0,0),(2,0,0),(4,0,0)])
    test_shape("square", [(1,1,0),(-1,1,0),(-1,-1,0),(1,-1,0)])
    test_shape("regular tetrahedron", [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)], (0,F(2,3)))
    eta = F(1,1000)
    length_spread = ((1+2*eta)/(1-2*eta))**16
    upper = F(3*3*768,81)*eta*length_spread
    lower = F(2,3)/length_spread
    assert upper < F(1,8) and lower > F(1,2)
    print(f"Ball radius/edge = {eta}. Curvature absolute upper bound {upper} ({float(upper):.8f})")
    print(f"Signed squares lower bound {lower} ({float(lower):.8f})")
    check_memory()
    print("D PASS")

if __name__ == "__main__":
    main()
