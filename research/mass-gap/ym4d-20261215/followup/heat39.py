"""Finite tests for PC39 and HI39. Python 3 standard library. No Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, prod, sinh

ell, v, u, g = (Q(s) for s in ('1.499', '.748', '.72', '.88'))
assert 2*v <= ell and 2*u <= ell and 2 - 3*v/2 <= g
b = g - ell
full = [2+b-2*u, 2+b-ell, b, 2*b+u, b+u-ell/2, Q(1,2)+u-ell]
row = [1+b-2*u, 1+b-ell, b, Q(1,2)-ell]
assert max(full) == Q('-.059') and max(row) == Q('-.619')
assert b+u > 0  # crude Hessian fails
print('PC39 exponents, full / row / crude', max(full), max(row), b+u)

# Exact history enumeration up to floating point. Hidden sign H induces dependence.
# Conditional on H, pairs have prescribed first and product moments.
variance, cross = .8, .65
mean = exp(-variance/2)/2
gamma = exp(-variance)*(sinh(cross)/cross-1)/4
d = gamma/8
pair_moment = mean**2 + gamma
N = 5
signs = (-1,1)
strings = list(product(signs, repeat=N))
def law(h, x, y):
    return (1+(x+y)*(mean+h*d)+x*y*pair_moment)/4
assert all(law(h,x,y) > 0 for h,x,y in product(signs,repeat=3))
J = {(x,y): sum(prod(law(h,s,t) for s,t in zip(x,y))
                for h in signs)/2 for x in strings for y in strings}
assert abs(sum(J.values())-1) < 1e-12
P = {x:sum(J[x,y] for y in strings) for x in strings}
I = sum(p*log(p/(P[x]*P[y])) for (x,y),p in J.items())
bound = 0.
for i in range(N):
    pred = {}
    for t in product(signs, repeat=i):
        denom = sum(P[x] for x in strings if x[:i]==t)
        pred[t] = sum(P[x]*x[i] for x in strings if x[:i]==t)/denom
    error = sum(P[x]*abs(pred[x[:i]]-mean) for x in strings)
    signal = sum(p*(x[i]-pred[x[:i]])*y[i] for (x,y),p in J.items())
    assert error <= d+1e-13 and signal >= gamma-3*d
    bound += signal**2/2
assert I >= bound >= N*gamma**2/8
print('HI39 paired information / residual bound / floor', *('%.9g'%x for x in
      (I,bound,N*gamma**2/8)))
# A perfectly copied single shared fair sign. All but the first predictor are exact.
shared_I = log(2)
assert 1/2 <= shared_I < N/2
print('Shared sign, actual / spurious sum', round(shared_I,7), N/2)

# An exactly summed periodic reversible chain tests the oddness step AN34 (7).
# This is a control for the sign and row count, not a replacement Wilson law.
s = (-1,1)
length, m = 12, 5
stay = Q(49,50)
def circle_test(coeffs, odd):
    norm2 = diagonal = 0
    for x in product(s, repeat=length):
        jumps = sum(x[j-1] != x[j] for j in range(length))
        prob = stay**(length-jumps) * (1-stay)**jumps
        vals = [c * (x[j+1] + (-1 if odd else 1)*x[j]) for j,c in enumerate(coeffs)]
        norm2 += prob * sum(vals)**2
        diagonal += prob * sum(a*a for a in vals)
    return norm2/diagonal
assert 2*m < length
odd_ratio = circle_test((2,-3,1,-4,2), True)
even_ratio = circle_test((1,)*m, False)
assert 1 < odd_ratio <= 3 < even_ratio
print('Row cost, odd varying / even equal', *(round(float(x),7) for x in (odd_ratio,even_ratio)))
