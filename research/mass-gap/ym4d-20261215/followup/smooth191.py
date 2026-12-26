"""Finite checks of AS191's signed smoothing on S^3, standard library."""
from fractions import Fraction as Q
from math import comb, sin, cos, exp, fsum, pi

k = 6
def fourier(n, m):
    return max(Q(0), 1-Q(abs(m),n))

def hat(m):
    return -2*fourier(k,m) + 5*fourier(2*k,m) - 2*fourier(4*k,m)

for m in range(-k, k+1):
    assert hat(m) == 1
assert not all(fourier(k,m) == 1 for m in range(k+1))
assert sum(hat(m) for m in range(-4*k,4*k+1)) == 0
assert sum((-1 if m%2 else 1)*hat(m) for m in range(-4*k,4*k+1)) == 0
assert 2*(2*k)-k != 0  # V_k would leave a singular Haar density at the pole

# Check adjoint transfer against a conditional tilt.  Use normalized zonal
# harmonics sin((n+1)r)/((n+1)sin r) in the scalar quaternion coordinate p.
# The original multiplier times score p and tilt exp(6p) is integrated by
# radial summation. The shifted test independently integrates directions u
# in [-1,1] by expanding powers of p cos(t) - sqrt(1-p^2) u sin(t).
def radial_poly(n):
    return {n-2*j: (-1)**j * comb(n-j,j) * 2**(n-2*j) / (n+1)
            for j in range(n//2+1)}

def fejer(n,t):
    return (sin(n*t/2)/sin(t/2))**2 / n

def integral(n):
    count = 96
    weights = []
    for j in range(count):
        t = 2*pi*(j+0.5)/count
        mass = (5*fejer(2*k,t)-2*fejer(k,t)-2*fejer(4*k,t))/count
        weights.append((cos(t),sin(t),mass))
    terms = []
    for m, c in radial_poly(n).items():
        for h in range(0,m+1,2):
            w = fsum(mass*ct**(m-h)*st**h for ct,st,mass in weights)
            terms.append((c*comb(m,h)*w/(h+1),m-h,h))
    direct, shifted = [], []
    for j in range(count):
        r = pi*(j+0.5)/count
        p,q = cos(r),sin(r)
        b = 2*q*q*exp(6*p)*p/count
        direct.append(b*sin((n+1)*r)/((n+1)*q))
        shifted.append(b*fsum(c*p**a*q**h for c,a,h in terms))
    return fsum(direct),fsum(shifted)

for degree in (4,6,10):
    d,s = integral(degree)
    eig = sum(hat(m) for m in range(-degree,degree+1,2))/(degree+1)
    assert abs(s-float(eig)*d) < 1e-10
    if degree <= k:
        assert abs(d-s) < 1e-10
    else:
        assert abs(d-s) > 1e-5
    print("degree / eigenvalue / direct minus shifted",degree,eig,d-s)
