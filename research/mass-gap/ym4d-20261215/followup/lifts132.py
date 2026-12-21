"""LP132. Deterministic small checks. No Wilson measurements."""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, factorial, fsum, log, log1p, pi, sin, sqrt

# Normalized semicircle quadrature from the SU(2) class-angle law.
data = [(j * pi / 80, cos(j*pi / 80), sin(j*pi / 80)**2 / 40)
        for j in range(1, 80)]
assert abs(fsum(w for _, _, w in data) - 1) < 1.e-14


def direct_multiplier(v, k):
    # Average at x_1 = cos(theta) of Re(x_1 + i x_2)^k over S^2.
    # The conditional x_2 is uniform on [-sin(theta),sin(theta)].
    return fsum(w*exp(v*x)*sin((k+1)*a)/((k+1)*sin(a)) for a,x,w in data) / \
        fsum(w*exp(v*x) for _,x,w in data)


def series_multiplier(v, k):
    w = [(v*v/4)**j / (factorial(j)*factorial(j+1)) for j in range(65)]
    return (v/2)**k * fsum(z*factorial(j+1)/factorial(j+k+1)
                             for j,z in enumerate(w)) / fsum(w)


for radius, k in product([1., 5., 17.], [1, 2, 4, 7]):
    a = direct_multiplier(radius, k)
    b = series_multiplier(radius, k)
    assert abs(a-b) < 3.e-14
    assert (radius/(radius+2*k+2))**k <= b <= min(1., 6*radius/(k*(k+2)))
    assert abs(series_multiplier(radius, k+1)-a) > 1.e-10

alpha = series_multiplier(3., 1)


def gaussian(u):
    # f(x) = 1 + alpha*x_1 against Haar.  Conditional y = Y/|Y| has
    # likelihood 1+alpha*y_1*E_phi[x.y] at the fixed radius r=|Y|.
    norm = d = tang = radial = 0.
    dr = .04
    for j in range(1, 420):
        r = j*dr
        kappa = sqrt(u)*r
        weights = [w*exp(kappa*x) for _,x,w in data]
        z = fsum(weights)
        m = fsum(t*x for t,(_,x,_) in zip(weights,data))/z
        var = fsum(t*(x-m)**2 for t,(_,x,_) in zip(weights,data))/z
        p = .5*dr*r**3 * exp(-.5*(u+r*r))*z
        norm += p
        for _, y, w in data:
            factor = 1 + alpha*m*y
            d += p*w*factor*log(factor)
            tang += p*w*(alpha*m/kappa)**2*(1-y*y)/factor
            radial += p*w*(alpha*y*var)**2/factor
    assert abs(norm - 1) < 2.e-8
    return d, tang, radial


raw = fsum(w*(1+alpha*x)*log1p(alpha*x) for _,x,w in data)
last = 0.
for u in [.5, 3., 16.]:
    d, tan, rad = gaussian(u)
    step = 1.e-4
    twice_derivative = (gaussian(u+step)[0]-gaussian(u-step)[0])/step
    assert last < d < raw
    assert abs(twice_derivative-tan-rad) < 1.e-8
    assert abs(twice_derivative-tan) > 1.e-6     # dropped radial part
    last = d

# Check the common prefix and two independent conditional pairs exactly.
# Nonuniform stationary pi with refresh transfer I*r + (1-r)*pi.
pi0 = [Q(1, 5), Q(3, 10), Q(1, 2)]
r0 = Q(3, 5)
labels = range(3)


def law(d, e):
    def kernel(i, j, n):
        return 1-r0**n + (i == j)*r0**n/pi0[i]
    return {(i,j): pi0[i]*pi0[j]*kernel(i,j,d)*kernel(i,j,e) /
            (1+2*r0**(d+e)) for i,j in product(labels,repeat=2)}


q, f = law(1, 2), law(1, 1)
assert sum(q.values()) == sum(f.values()) == 1
mq = [sum(q[i,j] for j in labels) for i in labels]
mf = [sum(f[i,j] for j in labels) for i in labels]
div = lambda a,b: fsum(float(x)*log(x/y) for x,y in zip(a,b))
first = div(mq,mf)
assert first > 0
price = first
for i in labels:
    p = [q[i,j]/mq[i] for j in labels]
    h = [f[i,j]/mf[i] for j in labels]
    for alt in [h,mq]:
        price += float(mq[i]) * div(p,alt)
        pair = {(j,k): p[j]*alt[k] for j,k in product(labels,repeat=2)}
        repeated = sum(w*(j-k)**2 for (j,k),w in pair.items())
        fresh = sum(w*v*(j-k)*(l-m) for (j,k),w in pair.items()
                    for (l,m),v in pair.items())
        assert fresh == sum(j*(p[j]-alt[j]) for j in labels)**2 < repeated
expected = div(q.values(), f.values()) + div(q.values(), [mq[i]*mq[j] for i,j in q])
assert abs(price - expected) < 1.e-13 < first
g = log(1+2*r0**2)
assert g <= expected <= 3*g

# Exact earlier successes are normalized before the current step.
# Two conditional pairs of smoothed forecasts 1 +/- alpha_i exp(-3v) x_1.
prefixes = [(.2, .15), (.8, alpha)]


def survivor(v):
    mass = derivative = wrong = 0.
    for probability, amp in prefixes:
        a = amp*exp(-3*v)
        c = fsum(w*(1+a*x)*(1-a*x) for _,x,w in data)
        mass += probability*c
        derivative += 2*probability*fsum(w*a*a*(1-x*x) for _,x,w in data)
        wrong -= probability*log(c)
    return -log(mass), derivative/mass, wrong


v = .08
cost, drop, wrong = survivor(v)
fd = (survivor(v-1.e-5)[0]-survivor(v+1.e-5)[0])/2.e-5
assert abs(drop-fd) < 1.e-9 and wrong > cost+1.e-5
# Opposite vMF forecasts give rare survival, even with a bounded score.
for b in [8., 16., 32.]:
    z = fsum(w*exp(b*x) for _,x,w in data)
    c = fsum(2*w/(exp(b*x)+exp(-b*x)) for _,x,w in data)/z
    assert -log(c)>1 and 0 < c < 1/b

# Gapped binary, massless radial distribution, and one invisible zero.
for t in [16, 32, 64]:
    cold = log1p(exp(-t))
    light = fsum(3*((j+.5)/4096)**2 * log1p(exp(-t*(j+.5)/4096))
                 for j in range(4096))/4096
    assert cold < exp(-.9*t) < light
    assert 4. < light*t**3 < 6.
    assert 0 < log(2)/t**6 < light
print("LP132 multipliers, radial score, fresh posterior pairs, row prices, survivor tilt and rates passed")
