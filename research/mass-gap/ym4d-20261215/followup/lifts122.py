"""Finite self-checks for lifts122. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import log, log1p

# Two opposite copies of a finite array, with a common latent sign on
# each side and a positive symmetric two-state transition between them.
# These check the entropy and reflection steps, not Wilson hypotheses.
mx, my, mz = 2, 2, 2
n = mx * my * mz
signs = (-1, 1)
amp = [Q(1 + j % 3, 4) * (-1)**j for j in range(n)]
r = Q(3, 5)
def law(pref, a, h):
    p = Q(1)
    for j, t in enumerate(pref):
        p *= (1 + h*t*amp[a+j])/2
    return p
def predict(pref, a):
    u, v = (law(pref, a, h) for h in signs)
    return amp[a+len(pref)]*(v-u)/(u+v)
def entropy(ps):
    return -sum(float(p)*log(float(p)) for p in ps if p)
def H(a, b):
    return entropy(sum(law(seq, a, h) for h in signs)/2
                   for seq in product(signs, repeat=b-a))
plane = my*mz
Hx = H(0, plane) + H(plane, n) - H(0, n)
Hy = [H(a, a+mz) + H(a+mz, a+plane) - H(a, a+plane)
      for a in (0, plane)]
cost = Hx + sum(Hy)
assert abs(cost - (sum(H(a, a+mz) for a in range(0,n,mz))-H(0,n))) < 1e-12
p2 = l2 = pred_loss = residual = posterior_cross = Q(0)
for k in range(n):
    a = k - k%mz
    z = {h: Q(0) for h in signs}
    for pre in product(signs, repeat=k):
        p, ell = predict(pre,0), predict(pre[a:],a)
        pk = sum(law(pre,0,h) for h in signs)/2
        p2 += pk*p*p
        l2 += pk*ell*ell
        pred_loss += pk*(p-ell)**2
        for h in signs:
            z[h] += law(pre,0,h)*p
    assert z[1] == -z[-1]
    # Independent redraws on the two sides give the product of the
    # respective posterior means. Check also by explicit pair summation.
    residual += r*(amp[k]-z[1])**2
    posterior_cross += sum((1+r*h*j)/4 * (amp[k]*h-z[h])*(amp[k]*j-z[j])
                           for h,j in product(signs, repeat=2))
assert p2 == l2 + pred_loss and float(pred_loss) <= 2*cost + 1e-12
assert residual == posterior_cross
# The opposite real readings determine their common latent sign.
def joint(seq,j):
    return sum(law(seq,0,h)*(1+r*h*j)/4 for h in signs)
I = H(0,n)+log(2)-entropy(joint(seq,j) for seq in product(signs,repeat=n)
                           for j in signs)
assert float(residual**2) <= 2*n*I + 1e-12
lhs = float(sum(x*x for x in amp)/n)**0.5
rhs = ((float(l2)+2*(mx*Hx+mx*my*max(Hy)))/n)**0.5 + (2*I/n/float(r*r))**0.25
assert lhs <= rhs + 1e-12
print("lifts122 entropy splits, conditional means and reflected sum pass")

# Independent symmetric two-state modes, physical energy log(2).
# S=4^k, m=k, d=k*m, C=1/log(2), T=8d. The ordinary periodic
# correlation is (r^d+r^(s-d))/(1+r^s), s=m*S. Exponents below are exact.
for k in range(2,8):
    S = 4**k
    N = S**3
    rho = Q(2**(S-k)+2**k, 2**S+1)
    assert Q(1,2**k) <= rho <= Q(2,2**k)
    x = float(rho)
    I = N*((1+x)*log1p(x)+(1-x)*log1p(-x))/2
    G = N*log1p(1/S)
    assert 0.49*S**2 <= min(I,G) and max(I,G) <= 2*S**2
    assert N*log1p(S**-4) <= 1.00000001/S
    # A neutral sign of rate log(2)/S^2 leaves the early exponent unchanged.
    assert 1 + 2**(-1/(4*S)) > 1.98
print("lifts122 early power two, late trace and hidden-sign controls pass")
