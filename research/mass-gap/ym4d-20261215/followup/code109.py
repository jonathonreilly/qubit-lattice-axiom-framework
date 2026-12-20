"""PC109. Exact rational checks for two binary blocks of two cells."""
from fractions import Fraction as Q
from itertools import product
from math import prod

m, N = 2, 2
a = (Q(12, 13), Q(5, 13))
b = a[::-1]
q = (a, b)
c = sum(x*y for x, y in zip(a, b))
l = c**m
# Choose t on the rational conic (1+ut)^2 = 1+2tl+t^2.
u = Q(3, 5)
t = 2*(u-l)/(1-u*u)
sqB = 1+u*t
B = 1+2*t*l+t*t
assert sqB*sqB == B and 0 < t < l
eta = ((1+t*l)/sqB)**N
M = 2+2*eta
X = list(product(range(2), repeat=m*N))
Z = [None]+list(product(range(2), repeat=N))
w = {z: t**sum(z)/sqB**N if z else Q(1) for z in Z}
amp = {(z,x): prod(q[z[i//m] if z else 0][j] for i,j in enumerate(x))
       for z in Z for x in X}
F = {x: sum(w[z]*amp[z,x] for z in Z) for x in X}
F0 = {x: amp[None, x] for x in X}
F1 = {x: F[x]-F0[x] for x in X}
assert sum(y*y for y in F.values()) == M
assert sum(F0[x]*F1[x] for x in X) == eta
pin = {z: sum(amp[z,x]*F[x] for x in X) for z in Z}
T = {(x,y): sum(w[z]*amp[z,x]*amp[z,y]/pin[z] for z in Z)
     for x in X for y in X}
assert all(sum(T[x,y]*F[y] for y in X) == F[x] for x in X)
mu = {z: pin[z]*w[z]/M for z in Z}
J = {(z,h): w[z]*w[h]*sum(amp[z,x]*amp[h,x] for x in X)/M
     for z in Z for h in Z}
for z in Z:
    assert sum(J[z,h] for h in Z) == mu[z]
    for h in Z:
        H = sum(amp[z,x]*amp[h,x] for x in X)
        assert J[z,h] >= H*mu[z]*mu[h]
        if z is None or h is None:
            other = z if h is None else h
            expected = (t*l)**sum(other)/sqB**N if other else Q(1)
        else:
            expected = prod(t**(r+s)*l**(r != s)/B for r,s in zip(z,h))
        assert M*J[z,h] == expected
sign = {z: 1 if z is None else -1 for z in Z}
assert sum(sign[z]*mu[z] for z in Z) == 0
assert sum(sign[z]*sign[h]*J[z,h] for z in Z for h in Z) == (1-eta)/(1+eta)
print('normalized row and pin transfers verified:', len(X), 'rows,',len(Z),'pins')
print('c =',c,'t =',t,'family overlap =',eta)

count = 0
for mask in X:  # 1 erases the link
    obs = {}
    for x in X:
        y = tuple(k if not d else None for k,d in zip(x,mask))
        obs.setdefault(y, []).append(x)
    for y, rows in obs.items():
        LR = Q(1)
        for i in range(N):
            block = y[m*i:m*(i+1)]
            k = block.count(None)
            sqL = prod(b[j]/a[j] for j in block if j is not None)
            LR *= (1+2*t*c**k*sqL+(t*sqL)**2)/B
        p0 = sum(F0[x]**2 for x in rows)
        p1 = sum(F1[x]**2 for x in rows)
        assert p1 == LR*p0
        signed = sum(sign[z]*w[z]*amp[z,x]*F[x] for z in Z for x in rows)
        assert signed == p0-p1
        count += 1
print('retained likelihood and signed marginal verified:',len(X),'masks,',count,'cells')
