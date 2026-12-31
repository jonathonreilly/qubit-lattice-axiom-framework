"""Rational controls for the two-core estimate; no eigensolver."""
from fractions import Fraction as F
from itertools import product


def soft(tau, z, t):
    return 1 - z / tau + max(0, z-tau*t) * z**2 / (tau*t)


for i in range(1, 13):
    tau = F(i, 12)
    t = tau/(1+tau)
    vals = [soft(tau, t*j/48, t) for j in range(49)]
    assert vals[-1] == 2*t*(1-t)
    assert all(v > w for v,w in zip(vals,vals[1:]))
    for n in (24,48,96):
        k = (n*tau-1)/(n-1)
        assert (1-t)*(1+(n-1)*k)/n == t
        assert 0 <= (1-t)*(1-k)/n < t
        d = 2*t*(1-t) + (1-t)**2 * (1-F(1,n)) * (1-k/tau)
        assert d >= vals[-1] and d - vals[-1] <= 1/(n*tau)

# Compute ell*g exactly even though g itself is normalized by a square root.
miss = False
for v in product(range(6), repeat=4):
    if not any(v):
        continue
    h = sum(v)
    s = sum(x*x for x in v)
    ell_sq = F(h*h,4*s)
    mass = lambda factor: sum(min(1, F(factor*h*x,s)) for x in v)/F(4)
    assert mass(2) >= ell_sq
    miss |= mass(1) < ell_sq
assert miss
print('two-core algebra controls passed')

# 2 sqrt(t) f_i=k v_i/4, with f_i=2 v_i/sqrt(s).
for v in product(range(5), repeat=4):
    if not any(v):
        continue
    s = sum(x*x for x in v)
    for k in range(1, 6):
        t = F(s*k*k, 256)
        if t <= min(F(sum(v)**2, 4*s), F(1, 2)):
            assert sum(min(F(1),F(k*x,4)) for x in v)/4 >= t
for i in range(1, 17):
    a = F(i, 16)
    for j in range(i+1):
        z = F(j, 16)
        delta = a-z
        for r in (z, a, (z+a)/2):
            assert (a-2*z)*r+z*z <= delta*max(z,delta) <= a*delta

# Mixed two-block extremizers.
for tau in (F(1, 7), F(1, 3), F(3, 4), F(1)):
    t = tau/(1+tau)
    for n in (32, 256, 2048):
        eta = F(1, n)
        k = (n*tau-1)/(n-1)
        top = eta+(1-eta)*t
        z = (1-eta)*t
        minor = (1-eta)*(1-t)*(1-k)/n
        assert 0 <= minor < z < top
        assert top+z+(n-1)*minor == 1
        deficit = (2*t*(1-t)*(1-eta/tau)
                   + (1-t)**2 * (1-F(1,n))*max(0,1-(eta+(1-eta)*k)/tau))
        assert abs(deficit-2*t*(1-t)) <= 2/(tau*n)
        assert F(1)-z/top == eta/top
        if deficit < 2*t*(1-t):
            e = 2*t*(1-t)-deficit
            assert 1-z/top >= e**2*tau**2/(16*t)

# Conditional midpoint assignment with exact affinity.
p = [F(9,25), F(16,25)]
q = p[::-1]
expect = F(0)
for i,j in product(range(2), repeat=2):
    a,b = p[i]*q[j],p[j]*q[i]
    expect += a*2*p[0]*p[1]/(a+b)
assert expect == F(24,25)**2
for k in range(1, 7):
    for j in range(41):
        c = F(j,40)
        assert max(0,1-k*c) <= (1-c*c)**(k*k)
assert F(8,9)**16 < F(4,25) < F(8,25)
assert F(1,2)**4 < F(4,9) < F(1,2)
r, p = 1-F(1,2**60), F(1,2**80)
u, v = 1-p+r*p, p+r*(1-p)
assert abs(v/(1+r)-F(1,2)) < 1-r
assert (1-r)**2*p*(1-p)/(u*v) < F(1,2**160)
assert 2*p*(1-p) < F(1,2**79)
print("AH313 residual, sharp blocks, rare sign and assignment controls passed")
