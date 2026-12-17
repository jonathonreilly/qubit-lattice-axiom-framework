"""ST55. Rational margins and adversarial Wilson one-link diagnostics."""
from fractions import Fraction as F
from math import cos, sin, pi, exp, factorial, sqrt, sinh, cosh, acos
from scipy.integrate import quad
from scipy.optimize import brentq

# Rational estimates. Machin's identity follows by the tangent addition law.
pilo = 16 * sum((-1)**i * F(1, (2*i+1)*5**(2*i+1)) for i in range(4)) - F(4, 239)
assert F(8, 9)/pilo < F('.283')
assert sum(F(-3, 2)**k/factorial(k) for k in range(10)) > F('.223')
assert F(5, 6)/16 < F('.229')**2
a = (F('.27')-F('.229'))/4
b = -F('.033')*F('.223')*2
c = F('.27')-F('.283')+F('.033')*F('.223')*5/2
assert (a,b,c) == (F('.01025'),-F('.014718'),F('.0053975'))
assert b*b-4*a*c < 0
assert 18*F('.27')*F(50,243) == 1
print("quadratic discriminant", b*b-4*a*c, "beta boundary", F(50,243))

# Direct scalar projection by latitude, including perpendicular fields.
def projected(a, b):
    def weight(t):
        z = b*sin(t)
        return exp(a*cos(t)-sqrt(a*a+b*b))*sin(t)**2*(sinh(z)/z if z else 1)
    def read(f, hi=pi):
        return quad(lambda t: weight(t)*f(cos(t)), 0, hi,
                    epsabs=1e-13, epsrel=1e-12)[0]
    Z = read(lambda x: 1)
    m = read(lambda x: x)/Z
    return (m, read(lambda x: x-m, acos(m))/Z,
            read(lambda x: (x-m)**2)/Z)

worst, worst_abs = 0., 0.
for a0 in (-11,-2,-.1,0,.01,1,9):
    for b0 in (0,.001,.35,2,10,21):
        m,d,v = projected(a0,b0)
        fitted = brentq(lambda r: projected(r,0)[0]-m,-25,25)
        assert d <= projected(fitted,0)[1]+1e-11
        assert d <= 2/(3*pi)+1e-12
        assert v <= .27
        worst = max(worst, d)
        worst_abs = max(worst_abs, v)
assert abs(worst-2/(3*pi)) < 1e-13 and abs(worst_abs-.25) < 1e-13
print("hemisphere and chord-linear derivative maxima %.10f %.10f" % (worst,worst_abs))

# E[B] in zero field, from independent radius and angle integrals.
rad = quad(lambda t: (1-cos(t))*sin(t)**2/pi, 0, pi)[0]
ang = quad(lambda t: 2*sin(t)**3/pi, 0, pi)[0]
assert abs(2*rad*ang/3 - 8/(9*pi)) < 1e-13
assert 2*rad*ang/3 > .27  # dropping the Haar correction fails
assert projected(0,0)[2] > 2/(3*pi)  # TV does not bound a signed test at unit cost

# The path from x to x+e1 through x +/- e_nu on side four, time 0..4.
# (edge, sign) is the canonical positive link and its traversal orientation.
def shift(x,nu,d=1):
    y = list(x)
    y[nu] += d
    if nu: y[nu] %= 4
    return tuple(y)
x = (2,0,0,0)
paths = []
for nu in (0,2,3):
    y = shift(x,nu,-1)
    paths += [(((x,nu),1), ((shift(x,nu),1),1), ((shift(x,1),nu),-1)),
              (((y,nu),-1), ((y,1),1), ((shift(y,1),nu),1))]
others = {e for path in paths for e,_ in path}
assert len(others)==18 and (x,1) not in others
assert all(0 < base[0] < 4 for base,axis in others)

# Use a genuine commuting SU(2) subgroup. Numerically differentiate the
# expectation with each separate boundary perturbation at the same star.
def field(beta, link, t, cancel=True):
    angles = [pi*(cancel and k%2) + sum(t*s for e,s in p if e==link)
              for k,p in enumerate(paths)]
    return beta*sum(cos(a) for a in angles), beta*sum(sin(a) for a in angles)
for beta in (.2,2/9,1,10):
    means = []
    dt = 1e-5
    for e in others:
        def obs(t):
            b,a = field(beta,e,t)
            return projected(a,abs(b))[0]
        means.append(abs(obs(dt)-obs(-dt))/(2*sin(dt)))
    assert max(abs(z-beta/4) for z in means)<2e-8
    if beta >= 1: assert sum(means)>1
    print("18-neighbor derivative sum at beta %.7g equals %.8f" % (beta,sum(means)))
assert abs(field(10,None,0,False)[0]-60)<1e-12
assert abs(field(10,None,0)[0])<1e-12

# Plant a false pass caused by ignoring the temporal neighbors.
assert 12*.27*.25 < 1 < 18*.25*.25
alpha = brentq(lambda a: .54*.2*(6+cosh(a)+2*cosh(a/2))-1,0,4)
assert .54*.2*(3+6*cosh(alpha/2)) < 1
print("beta 0.2 alpha %.9f angle^2 upper at j=1 %.9f" %
      (alpha,.5/cosh(alpha)**2))

# Enumerate complete slab link adjacencies with the boundary links frozen.
from itertools import product
for j in (1,2,5):
    graph = {}
    for v in product(range(2*j+1),range(4),range(4),range(4)):
        for a in range(4):
            if a==0 and v[0]==2*j: continue
            for b in range(a+1,4):
                face = {(v,a),(v,b),(shift(v,a),b),(shift(v,b),a)}
                for link in face:
                    graph.setdefault(link,set()).update(face-{link})
    free = {e for e in graph if e[1]==0 or e[0][0] not in (0,2*j)}
    degrees = [len(graph[e] & free) for e in free]
    assert len(free)==(8*j-3)*4**3
    assert all(len(graph[e])==18 for e in free)
    assert all(len(graph[e]&free)==3 for e in graph.keys()-free)
    assert F(sum(degrees),len(free))==18*(1-F(1,8*j-3))
    assert (max(degrees)==18)==(j>=2)
    assert F(5,18)*F(sum(degrees),4*len(free)) >= 1
    print("interval",2*j,"max and mean free degrees",max(degrees),F(sum(degrees),len(free)))
