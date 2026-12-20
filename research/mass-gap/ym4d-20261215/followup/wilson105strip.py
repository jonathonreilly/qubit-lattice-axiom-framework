"""WS105 joint insertion and a failure for independent replacements."""
from fractions import Fraction as F
from itertools import product

I = range(2)
H, G = [F(3,5), F(4,5)], [F(4,5), F(3,5)]


def step(x):
    return [(3*x[i]+x[1-i])/4 for i in I]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


X, Y = step(H), step(G)
r = dot(H, X)
assert dot(G, Y) == r and dot(H, H) == dot(G, G) == 1
alpha = F(1, 3)
v, w = [X[1], -X[0]], [Y[1], -Y[0]]
C = [[alpha*H[i]*G[j]/r + v[i]*w[j]/12 for j in I] for i in I]
assert all(0 < C[i][j] < 1 for i, j in product(I, repeat=2))
assert [dot(row, Y) for row in C] == [alpha*h for h in H]
assert [dot(col, X) for col in zip(*C)] == [alpha*g for g in G]
law = [[X[i]*C[i][j]*Y[j]/(alpha*r) for j in I] for i in I]
p = [H[i]*X[i]/r for i in I]
q = [G[j]*Y[j]/r for j in I]
assert list(map(sum, law)) == p and list(map(sum, zip(*law))) == q
assert sum(p) == sum(q) == 1
L, R = step(G), step(H)
target = sum(L[i]*C[i][j]*R[j] for i, j in product(I, repeat=2))


def reconstruct(mass):
    return alpha*r*sum(mass[i][j]*L[i]*R[j]/(X[i]*Y[j])
                       for i, j in product(I, repeat=2))


independent = [[x*y for y in q] for x in p]
assert reconstruct(law) == target != reconstruct(independent)
print("Two exact marginals, crossing", target,
      "independent replacement", reconstruct(independent))
