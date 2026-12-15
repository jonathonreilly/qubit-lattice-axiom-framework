"""Exact finite algebra controls for the curl and shear calculations."""
import sympy as S

s, k = S.symbols("s k", positive=True)
p = S.Matrix([S.sqrt(s+k**2), k, 0, 0])
h = p*p.T/s - S.diag(1,-1,-1,-1)


def spin2(mu,nu,rho,sigma):
    return s**2*((h[mu,rho]*h[nu,sigma]+h[mu,sigma]*h[nu,rho])/2
                  - h[mu,nu]*h[rho,sigma]/3)


curl = k**2 * (spin2(0,2,0,2)+spin2(0,3,0,3))
assert S.simplify(curl - k**4*s) == 0
# A normalized rest projector counts both transverse polarizations.
assert S.simplify(k**2*spin2(0,2,0,2)-k**4*s) != 0

x = S.symbols("x0:3")
j = S.symbols("j0:3")
w = -sum(y*y for y in x)/2
for i,l in ((0,1),(1,2),(0,2)):
    angular_momentum = x[i]*j[l]-x[l]*j[i]
    integrated_curl = -S.diff(w,x[i])*j[l]+S.diff(w,x[l])*j[i]
    assert S.expand(integrated_curl-angular_momentum) == 0
    assert S.expand(integrated_curl+angular_momentum) != 0

# Direct angular average using a polar parametrization about axis 3.
z,phi = S.symbols("z phi", real=True)
transverse2 = k**2*(1-z**2)
delta = transverse2*S.cos(2*phi)
shear = 2*s**2 + 2*s*transverse2 + S.Rational(2,3)*delta**2
avg = S.integrate(shear, (z,-1,1),(phi,0,2*S.pi))/(4*S.pi)
assert S.simplify(avg - (2*s**2+4*s*k**2/3+8*k**4/45)) == 0
assert S.simplify(avg.subs(s,0)) != 0
# At the induction boundary, normalized to the target bound, the factor
# is 2*2^10 / 2^12 = 1/2. A falsely weaker smallness threshold breaks it.
assert 2*2**10 <= 2**12
assert 2*2**10 > 2**10

# (4) with general spatial tensor and arbitrary momentum.
pvec = S.Matrix(S.symbols("p1:4",real=True))
a,b,c,h,i,j = S.symbols("a b c h i j",real=True)
stress = S.Matrix([[a,h,i],[h,b,j],[i,j,c]])
traceless = stress - S.eye(3)*stress.trace()/3
current = stress*pvec
assert S.simplify(pvec.cross(current)-pvec.cross(traceless*pvec)) == S.zeros(3,1)
assert S.simplify(current-traceless*pvec) != S.zeros(3,1)
# A uniform rotation average can be replaced here by a finite tight frame:
# sum over three coordinate diagonal differences contributes 3 times the
# squared diagonal norm, then three rotated differences with weight 3/2
# contribute 6 times the sum of squared off-diagonal entries.
diagonal = (a-b)**2+(b-c)**2+(c-a)**2
off = (2*h)**2+(2*i)**2+(2*j)**2
assert S.simplify(diagonal+S.Rational(3,2)*off - 3*traceless.norm()**2) == 0
assert S.simplify(diagonal+off - 3*traceless.norm()**2) != 0
assert S.Rational(3,1) + 3*S.Rational(3,2) == 3*S.Rational(5,2)

# Balance in (A). The ratio M/f is denoted by y^(alpha+8).
y,alpha = S.symbols("y alpha",positive=True)
assert S.simplify(y**(alpha+8)*y**(-alpha)-y**8) == 0
assert S.simplify(y**(alpha+7)*y**(-alpha)-y**8) != 0
print("Curl, shear, rotation, induction, finite frame and exponent controls verified.")
