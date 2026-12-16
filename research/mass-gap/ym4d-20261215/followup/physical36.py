"""PH36. Exact filtered identities and finite discriminating controls, no sampling."""
from fractions import Fraction as F
from math import comb, exp, log, log1p, pi
import cmath

# Check restoration of a logarithmic pole by averaging every allowable
# subtraction. Compare in rational arithmetic as polynomials in x, using
# the *original* partial sums, not the binomial formula for the remainder.
K = 16
v, p, t = F(-2, 3), F(3, 7), F(7, 10)
prob = [comb(K-1,k)*p**k*(1-p)**(K-1-k) for k in range(K)]
assert sum(prob) == 1

def restored(x):
    # h=x^(K-1)+sum_{j=0}^{K-2} x^j/v^(j+1), D=h+1/(x-v).
    h = [v**(-j-1) for j in range(K-1)] + [F(1)]
    target = sum(c*x**j for j,c in enumerate(h)) + 1/(x-v)
    tail = sum(prob[k]*sum(h[j]*x**j for j in range(k,K)) for k in range(K))
    kernel = (1-p+p*x/v)**(K-1)/(x-v)
    assert tail + kernel == target
    return tail + (1-p+p*x/v)**K/(x-v) != target

assert all(restored(F(j,25)) for j in range(1,25))
# Direct rational derivative of the Taylor-corrected real log at v<0.
slope = sum(prob[k]*(t/v/(v-t) - sum(t**i/v**(i+1)
                                     for i in range(1,k+1))) for k in range(K))
assert slope == t/(v*(v-t))*(1-p+p*t/v)**(K-1)
assert slope != t/(v*(v-t))
print('rational restoration 24/24, extra-order and raw-slope mutants rejected')

# Compare inverse moment cancellation with a single unsigned contribution.
# For F=1+(w/r0)^K, |w_j|=r0, negative moments vanish up to K-1.
r0 = .61
roots = [r0*cmath.exp(1j*pi*(2*j+1)/K) for j in range(K)]
err = max(abs(sum((r0/z)**k for z in roots)) for k in range(1,K))
assert err < 1e-11 and r0**(1-K) > 1000
print('root block inverse moments through',K-1,'cancel, individual cost > 1000')

# Two-state factors. Enumerate every root of both periods in the principal
# log strip for R=2. For near-2 factors test the principal roots only.
b = 64
core = []
for R in [2.+k/500 for k in range(-5,6)]:
    for size in [4*b, 8*b]:
        for j in range(size):
            q = R*cmath.exp(1j*pi*(2*j+1)/size)
            z = 4/R*cmath.atanh(q)
            assert abs((cmath.tanh(R*z/4)/R)**size+1) < 1e-10
            if abs(z.imag) >= pi:
                continue
            w = cmath.tanh(z/4)
            xi = w**-2
            assert abs((1+xi)/2) < .85
            if R == 2.:
                assert abs(abs(1+xi)**2 - abs(xi)) < 1e-10
            if .60 < abs(w) < .65:
                core.append(w)
assert len(core) > b
assert len({(round(w.real,10),round(w.imag,10)) for w in core}) == len(core)
s = .999
r = .998
x = .5
cost = sum(-log(abs((x-w/s)/(1-x*w.conjugate()/s))) for w in core)
assert cost + 4*b*log(x) > 0
assert min((r/abs(w/s))**(4*b) for w in core) > 1e40
print('near-imaginary poles',len(core),'old log cost with contact > 0, filtered bases < .85')

# A, h as in the note. Check the asymptotic power and the extra slow sector.
A, h = 2., 2
for m in (10**5, 10**7):
    L = m**h
    b = 2*round(A*m*log(L)/2)
    rho = 1 - 2/(m+1)
    s = 1 - (1-rho)/log(L)
    theta = (1+(rho/s)**2)/2
    assert abs((2*b)*log(theta)/log(L)+4*A) < .40
    assert 3+4/h-4*A < 0
    hidden = 8*log1p(-2/(m*m+1))
    assert log1p(exp(b*hidden)) > .68
    # One settled finite-time test misses the tiny overlap. A later wait
    # recovers the slow ratio. All times below are in physical units.
    tiny = L**-12
    def ratio(wait):
        x = exp(-8*wait)
        y = tiny*exp(m*hidden*wait)
        return (x*exp(-8)+y*exp(m*hidden))/(x+y)
    assert ratio(0) < .001 and ratio(3*log(L)) > .999
    assert L**3/(log(L)**3) > L**2
print('critical exponent 4A, hidden log heat > .68, late ratio > .999')

# Moving logarithmic family. Restrict attention to the principal branch
# and enumerate both grids. The algebraic check of the depth formula
# supplements the asymptotic count in the note.
for power in (20, 40):
    delta = 1/power
    p = 1-2*delta
    size = 1024
    seen = 0
    for depth in [delta, 1.5*delta, 2*delta]:
        D = (2*cmath.atan(2).real)/(pi-depth)
        for grid in (size,2*size):
            for j in range(grid):
                root = 2*cmath.exp(1j*pi*(2*j+1)/grid)
                z = 2*cmath.atanh(root)/D
                if abs(z.imag) >= pi:
                    continue
                seen += 1
                w = cmath.tanh(z/4)
                assert 0 < 1-abs(w)**2 < 3*delta
                assert cmath.cosh(z/2).real < 2*delta
                assert abs(1-p+p/w**2) < 1
                assert abs(1/w**2) > 1
    assert seen > 100
print('moving family passes filtered region, unfiltered bases above one')
