"""PER50 finite controls. Standard library. Fractions except where indicated."""
from fractions import Fraction as F
from itertools import product
from math import acos, log, pi, sqrt


def show(*args):
    print(*(f"{float(x):.9g}" if isinstance(x, (float, F)) else x for x in args))


def need(test):
    if not test:
        raise AssertionError


bits = list(product(range(2), repeat=2))
weights = [(F(2, 3), F(1, 3)), (F(1, 4), F(3, 4))]
eigs = [F(4, 5), F(3, 4)]
p = [weights[0][i] * weights[1][j] for i, j in bits]
n = range(len(p))
pairs = list(product(n, repeat=2))
s = {}
for x, y in pairs:
    s[x, y] = F(1)
    for a in range(2):
        s[x, y] *= 1 + eigs[a] * (F(bits[x][a] == bits[y][a]) / weights[a][bits[x][a]] - 1)
S = {1: s}
for i in range(2, 21):
    S[i] = {(x, y): sum(S[i-1][x, z] * p[z] * s[z, y] for z in n) for x, y in pairs}
B = {i: sum(p[x] * S[2*i][x, x] for x in n) for i in range(1, 11)}
need(B[1] == F(41, 16))
J = {i: {(x, y): p[x] * p[y] * S[i][x, y]**2 / B[i] for x, y in pairs} for i in B}


def cross(a, b, x, y, u, v):
    return S[a][x, v] * S[b][u, y] / (S[a][x, y] * S[b][u, v])


def c(a, b):
    raw = square = bounded = 0
    for (x, y), (u, v) in product(pairs, repeat=2):
        pr = J[a][x, y] * J[b][u, v]
        w = cross(a, b, x, y, u, v)
        raw += pr * w
        square += pr * w**2
        bounded += pr * 2*w/(1+w*w)
    need(raw == bounded == B[a+b]/(B[a]*B[b]) and square == 1)
    return raw


C = {(a, b): c(a, b) for a, b in [(1, 1), (1, 2), (1, 3), (3, 3), (1, 5), (5, 5)]}
need(C[1, 3] != C[1, 1])
w = F(51, 100)
mix = (1-w)*C[3, 3] + w*C[1, 3]
show('circle B, c11, c13, c33, mixture', B[1], C[1, 1], C[1, 3], C[3, 3], mix)
later = (1-w)*C[5, 5] + w*C[1, 5]
show("circle mixture at 5", later)
need(later > F(1, 2) > mix > C[1, 1])
# Stationary first powers in each law. Condition on two crossed endpoints.
t = F(1, 4)
tail = wrong = second = 0
for x, v in pairs:
    mean = 0
    for y, u in pairs:
        prob = p[y]*S[2][x, y]*p[u]*S[4][u, v]
        z = cross(2, 4, x, y, u, v)
        mean += prob*z
        tail += p[x]*p[v]*prob*max(0, 1-z/t)
        second += p[x]*p[v]*prob*z*z
        wrong += J[2][x, y]*J[4][u, v]*z
    need(mean == S[2][x, v])
q = sum(p[x]*p[v]*max(0, 1-S[2][x, v]/t) for x, v in pairs)
need(0 < q <= tail and second > 1 and wrong != 1)
show('stationary q, Q, EW^2, wrong circle mean', q, tail, second, wrong)
# Direct total variation and rounded row signs. Float only below in this block.
for r in range(1, 8):
    k, h = S[2*r], S[2*r+2]
    tv = sum(p[x]*p[v]*abs(1-k[x, v]) for x, v in pairs)/2
    need(tv <= (1-t)**r+2*q)
    loss = var = chord = drift = 0.
    for x, v in pairs:
        overlap = sum(float(p[z])*sqrt(float(k[x, z]*k[v, z])) for z in n)
        angle = acos(min(1., overlap))
        prob = float(p[x]*p[v])
        var += 2*prob*angle/pi
        loss += 2*prob*float(S[2][x, v])*angle/pi
        chord += 2*prob*float(S[2][x, v])*(1-overlap)
        drift += prob*(float(k[x, v])*log(float(k[x, v]))-float(h[x, v])*log(float(h[x, v])))
    need(chord <= 2*drift+1e-12 and var+1e-12 >= 2*float(tv)/pi and loss**2 <= 2*drift+1e-12)
    if r in (1, 7):
        show('float r, TV, mean variance, mean energy, chord^2, 2D', r, tv, var, loss, chord, 2*drift)
# Long circle leg replacement with artificial Haar rescalings.
phi = [F(i+2, 6) for i in n]
L = {i: {(x, y): (3**i+1)*phi[x]*phi[y]*S[i][x, y] for x, y in pairs} for i in S}
mu = [F(1), F(1)]
for l in (2, 3):
    mu.append(mu[-1]*C[1, l-1])
    need(mu[l] == B[l]/B[1]**l)
M = {}
for l in range(4):
    for x, v in pairs:
        if l == 0:
            M[l, x, v] = (L[1][x, v], L[1][x, v]**2)
            continue
        i = 2*l-1
        norm = sum(J[i][a, b]*L[1][a, b]/L[i][a, b] for a, b in pairs)
        moment = sum(J[i][a, b]*(L[1][a, b]/L[i][a, b])**2 for a, b in pairs)
        need(moment/norm**2 == B[1]*B[i]/B[l]**2)
        col = {(a, b): L[1][x, a]*L[1][b, v]/(norm*L[i][a, b]) for a, b in pairs}
        M[l, x, v] = tuple(sum(J[i][pair]*col[pair]**h for pair in pairs) for h in (1, 2))
        if l > 1:
            need(norm != 1)
for l, k in [(0, 1), (2, 0), (1, 2), (2, 3), (3, 3)]:
    mean = second = 0
    for (x, y), (u, v) in product(pairs, repeat=2):
        factor = 2**(l+k)*mu[l]*mu[k]/(L[1][x, y]*L[1][u, v])
        val = factor*M[l, x, v][0]*M[k, u, y][0]
        exact = (F(2)/B[1])**(l+k)*S[2*l+1][x, v]*S[2*k+1][u, y]/(s[x, y]*s[u, v])
        need(val == exact)
        weight = J[1][x, y]*J[1][u, v]
        mean += weight*val
        second += weight*factor**2*M[l, x, v][1]*M[k, u, y][1]
    price = F(1)
    for a in (l, k):
        if a:
            price *= 4**a*B[2*a-1]/B[1]**(2*a-1)
    need(second == price <= 16)
    need(mean == 2**(l+k)*B[l+k+2]/B[1]**(l+k+2))
    show('legs, scaled mean, second', l, k, mean, second)
# A rare stationary cell has small total variation and order-one circle mass.
for eta in [F(1, 2), F(1, 10**6)]:
    z = 1-F(1, 10**12)
    tv = 2*eta*(1-eta)*z
    heat = 1+z
    purity = (1+z*z)/heat**2
    need(heat > F(199, 100) and tv <= 2*eta)
    show('sign eta, stationary TV, heat, purity', eta, tv, heat, purity)
print('Reusing one segment gives swap 1, whereas the stationary hinge above is positive.')
