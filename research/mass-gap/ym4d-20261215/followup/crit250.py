"""CC250 finite controls, run with python3 -E crit250.py."""
from fractions import Fraction as F
from itertools import product
from math import cosh, exp, log

# Translation covariance and determinant comparison (5).
# The normalized flat temporal row of length l has D=l.
for l in (2, 4, 10, 20):
    J = l // 2
    c = [[F(l - abs(j - k), l) for k in range(J)] for j in range(J)]
    assert sum(map(sum, c)) / J >= F(J, 2)
    assert max(map(sum, c)) <= l
    if J > 1:
        assert sum(map(sum, c)) / J > 1  # false independent shift model
    for signs in product((-1, 1), repeat=J):
        lhs = sum(sum(signs[j] for j in range(J) if j <= x < j+l)**2
                  for x in range(J+l-1))
        rhs = sum(signs[j]*signs[k]*c[j][k]
                  for j in range(J) for k in range(J))
        assert lhs == rhs * l
# For l=J=2 the covariance eigenvalues are 1/2 and 3/2.
# With phi(y)=y^2/2 the squared LHS in (5) is this reciprocal.
for u2 in (F(1, 100), F(1, 5), F(2, 5)):
    lhs = 1 / ((1-u2/2)*(1-3*u2/2))
    assert (1-u2)**(-2) < lhs <= 1/(1-2*u2)

# A shared entropy cost and the rare tail effect of dilution.
rho = (0.99, 0.01)
mu = (1-1e-12, 1e-12)
B = (0, 20)
H = sum(p*log(p/q) for p,q in zip(rho,mu))
a = sum(p*b for p,b in zip(rho,B))
b = log(sum(q*exp(y) for q,y in zip(mu,B)))
assert b < a <= b+H
for x in (2, 8, 20):
    eta = 1.e-6
    assert log(cosh(x)) < .9*x*x/2
    y = eta*x*x/2
    assert log(1+eta*(cosh(x)-1)) >= y-y*y/2

# Signed subset expansion, including an exactly repeated measurement.
eta = F(1, 8)
for vals in ((2, 3, 4), (8, 8, 8)):
    v = list(map(F,vals))
    a = F(1)
    for x in v:
        a *= 1-eta+eta*(x+1/x)/2
    b = F(0)
    for labels in product((-1,0,1), repeat=len(v)):
        w = F(1)
        for x,j in zip(v,labels):
            w *= (eta/2 if j else 1-eta)*x**j
        b += w
    assert a == b

# A normalized rare sign has tiny first moment and unit second moment.
n = 10000
p = F(1, n*n+1)
assert p*n - (1-p)/n == 0
assert p*n*n + (1-p)/n**2 == 1
assert 2*p*n < F(1,1000)
for rate in (0., 1., .01):
    m = 100
    r = exp(-rate/m)
    stay = (1+r)/2
    assert abs((2*stay-1)**m-exp(-rate)) < 1.e-12
print("CC250 overlap, entropy, signed thinning, rare and hidden controls passed")

# Weighted recoloring, with absolute time overlap.
z = (1, -2, 1)
J, K = 7, 3
w = {(i,j):sum(abs(z[u]*z[u+i-j]) for u in range(len(z))
                 if 0 <= u+i-j < len(z)) for i in range(J) for j in range(J)}
c = min(product(range(K), repeat=J),
        key=lambda a:sum(v for (i,j),v in w.items() if a[i]==a[j]))
for i in range(J):
    own = sum(w[i,j] for j in range(J) if j!=i and c[j]==c[i])
    assert own*K <= sum(w[i,j] for j in range(J) if j!=i) <= 16
print("CC250 weighted overlap control passed")

# One internal edge in four dimensions touches six boundary faces.
axes = range(4)
incident = {(0,j,b) for j in axes if j != 0 for b in (0,1)}
assert len(incident) == 6
# The ratio of two normalized one-face tilts pays two normalization costs.
reference = [F(1, 7), F(2, 7), F(4, 7)]
laws = []
for values in product((F(1), F(3)), repeat=3):
    q = [x*y for x,y in zip(reference, values)]
    laws.append([x/sum(q) for x in q])
assert max(a/b for u in laws for v in laws for a,b in zip(u,v)) <= 9
print("CC250 boundary density control passed")
