"""Finite diagnostics for CC46. No Wilson or asymptotic estimates from data."""
from math import asin, asinh, comb, cos, cosh, exp, log, pi, sin, sinh, sqrt
from fractions import Fraction as Q

# A positive one-mode representation. Build the reflected Gram by genuine
# translated vectors. Coefficients use forward differences with signs.
k, a = 9, 4
coeff = [(-1)**j * comb(k, j) for j in range(k+1)]
u = [(1, 0), (0, 1), (-1, 0), (0, -1)]
def v(j):
    return [Q(x, 2**(j+a)) for x in u[(a+j)%4]]
actual = sum(c*d*sum(p*q for p,q in zip(v(i),v(j)))
             for i,c in enumerate(coeff) for j,d in enumerate(coeff))
assert actual == Q(1, 4**a)*Q(5,4)**k
assert actual != Q(1, 4**a)*Q(1,4)**k
print('Gram forward differences', actual, 'phase deletion rejected')

# Failure if a very large spatial size is treated as a very fine UV mesh.
m, N, K = 128, 8192, 4
def nodes(eps):
    return [round(m*N*exp(K*cos(eps+(pi-2*eps)*(j+0.5)/(N+1))))
            for j in range(N+1)]
old, new = nodes(0), nodes(1/sqrt(m))
assert len(set(old)) < N+1
assert len(set(new)) == N+1
print('physical grid distinct counts', len(set(old)), len(set(new)),
      'minimum repaired step', min(a-b for a,b in zip(new,new[1:])))

# The coefficient test f(z,w) = T_d(z) T_d(w) / cosh(d*rho) is bounded by one
# on either ellipse with the other variable real in [-1,1]. It refutes
# replacing max(l,j) by l+j with a fixed constant as d grows.
def cheb(d, x):
    p, q = 1., x
    for _ in range(d):
        p, q = q, 2*x*q-p
    return p
rho, d = .4, 64
val = cheb(d,cosh(rho/2))**2/cosh(d*rho)
bad = cheb(d,cosh(.6*rho))**2/cosh(d*rho)
assert .49 < val < 1 and bad > 10
print('product ellipses half and widened', format(val,'.6g'), format(bad,'.6g'))

# Direct enclosing-rectangle test for the logarithmic image. Beyond the
# radius the imaginary tangent alone violates the smaller ellipse.
K, alpha, r = 24., 1.55, .69
rho = asinh(alpha/K)
ax, ay = K*cosh(rho/2), K*sinh(rho/2)
cost = (log(1-r)/ax)**2 + (asin(r)/ay)**2
assert cost < 1 and asin(.72) > ay
print('log disc ellipse cost',format(cost,'.6g'),'widened radius rejected')

# Principal-band averaging near alternating signs. Even steps alone miss them.
p, m = pi*128, 128
f = lambda j: (1-cos(p*j/m))**2 + sin(p*j/m)**2
all_steps = sum(f(j) for j in range(8,16))/8
even_only = sum(f(j) for j in range(8,16,2))/4
assert abs(all_steps-2) < 1e-10 and even_only < 1e-20
print('alternating mode mean squared differences',round(all_steps),round(even_only))
