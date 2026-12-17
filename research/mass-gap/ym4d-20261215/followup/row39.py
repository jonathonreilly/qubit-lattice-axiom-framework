"""Finite diagnostics for SR39. Uses no Wilson samples."""
from fractions import Fraction as Q
from math import asinh, cos, exp, fsum, pi, sin, sinh, sqrt

# Exponents in the path comparison. First entry is the residual.
L, u = Q('1.499'), Q('.72')
b, M = Q('.88')-L, (1+u)/2
powers = [2+b-2*u, 2+b-L, b+Q('.5'), 2*b+M, b+M-L/2, Q('.5')+M-L]
assert max(powers) == Q('-.059')
assert b+M > 0   # coarse field norm in place of curl
print('row powers', *(str(x) for x in powers), 'coarse', b+M)

# Direct temporal frequency sum on a circle vs the periodized line.
# Magnetic and complementary electric numerators on the same grid.
k = (1.25, -0.8, 0.55)
s2 = sum(x*x for x in k)
target = (s2-k[2]**2)*exp(-sqrt(s2)/2)/(2*sqrt(s2))
errors = []
electric = []
for m in (8, 16, 32, 64):
    n = 64*m
    a = [4*sin(x/(2*m))**2 for x in k]
    s = sum(a)
    kappa = 2*asinh(sqrt(s)/2)
    num = a[0]+a[1]
    for j in (0, 1, m//2, m, n//2):
        direct = m*fsum(cos(2*pi*l*j/n)*num/(s+4*sin(pi*l/n)**2)
                       for l in range(n))/n
        green = (exp(-kappa*j)+exp(-kappa*(n-j)))/(1-exp(-n*kappa))
        exact = m*num*green/(2*sinh(kappa))
        assert abs(direct-exact) < 5e-12
        if j == m//2:
            errors.append(abs(direct-target))
        if j == 0:
            # Electric face 03 has numerator a_0(time) + a_3.
            e = m*fsum((a[2]+4*sin(pi*l/n)**2)/(s+4*sin(pi*l/n)**2)
                       for l in range(n))/n
            electric.append(e)
            assert abs(e+direct-m) < 1e-11 and e > m-1
assert all(b < a/3 for a,b in zip(errors,errors[1:]))
assert electric[-1] > 7*electric[0]
print('magnetic fixed-mode errors', *(f'{x:.3g}' for x in errors))
print('equal-time electric multipliers', *(f'{x:.6f}' for x in electric))

# A time seam need not be rare in a row. Spatial face vertices
# at one time still have the same smallest common side as in 3D.
def side(vertices):
    h = 1
    while len({tuple(x//h for x in v) for v in vertices}) > 1:
        h *= 2
    return h
buckets = {}
for x in range(31):
    for y in range(31):
        face = [(x+i,y+j,7) for i in (0,1) for j in (0,1)]
        s = side(face)
        assert side([(15,*v) for v in face]) == s
        assert side([(t,*v) for v in face for t in (15,16)]) == 32
        buckets[s] = buckets.get(s,0) + 1
assert buckets[32] == 61
print('spatial face counts by side', sorted(buckets.items()), 'with time neighbor', 31**2)

# Independent centered spike plus standard normal. An abstract control.
for m in (10,100,1000):
    p = Q(1,m**3)
    second = 1 + p*m*m
    fourth = 3 + 6*p*m*m + p*m**4
    assert second-1 == Q(1,m) and fourth > m
print('spike control at m=1000', float(second), float(fourth))
