"""RC190. Finite normalization tests using the BC fixture."""
import math
from bridge import powers, tr, Q

t = [[Q(9, 10), Q(1, 5)], [Q(1, 5), Q(3, 5)]]
j, a, w = 16, 4, 4
k = powers(t, 2*j)
z = list(map(tr, k))
f = [math.sqrt(k[2*a][i][i]) for i in range(2)]
moment = h = direct = 0
for x in range(2):
    for y in range(2):
        p = k[j][x][y]**2/z[2*j]
        b = math.log(f[x]*f[y]/k[j][x][y])
        assert b >= 0
        moment += p*math.exp(b)
        h += p*b
        direct += f[x]*k[j][x][y]*f[y]/z[2*j]
assert abs(moment-direct) < 1e-14
assert h < math.log(moment) <= math.log(z[2*a]/z[2*j])
# Non-symmetric word, positive spectral terms.
lam = [Q(1), Q(3, 4)]
def b(d):
    return sum((1+u+3*v)**2*lam[u]**(d-2)*lam[v]**(2*j-2*w-d-2)
               for u in range(2) for v in range(2))

dmax = j-w
assert all(b(d)**(dmax-2) <= b(2)**(dmax-d)*b(dmax)**(d-2)
           for d in range(2, dmax+1))
assert b(dmax) != b(j)
for v in (1, 1.25, 1.5, 1.75, 2):
    omega = v/j
    def diag(n, x):
        return math.sqrt(math.sinh(omega)/(math.pi*(-math.expm1(-2*n*omega)))) * \
            math.exp(-math.sinh(omega)*math.tanh(n*omega/2)*x*x)
    floor = math.log1p(math.exp(-v))/2
    for x in (0, 1, 3):
        assert math.log(diag(2*a,x)/diag(j,x)) >= floor-1e-14
        assert floor > .06
print("RC190 finite comparisons passed", h, math.log(moment), math.log(z[2*a]/z[2*j]))
