"""Exact seam, reflection and tilt controls for AD48. Python standard library."""
from itertools import product
from math import prod

I = range(4)
S = [[(5, 2, 1, 2)[(j-i) % 4] for j in I] for i in I]
U = [[int((j-i) % 4 == 2) for j in I] for i in I]
Id = [[int(i == j) for j in I] for i in I]


def mul(X, Y):
    return [[sum(X[i][k]*Y[k][j] for k in I) for j in I] for i in I]


def scaled_difference(X, Y):
    return [[4*X[i][j]-Y[i][j] for j in I] for i in I]


def cycle(seam, *factors):
    A = seam
    for F in factors:
        A = mul(A, F)
    return sum(A[i][i] for i in I)


def quadratic(v, A):
    return sum(v[i]*A[i][j]*v[j] for i in I for j in I)


assert mul(U, S) == mul(S, U)
u, v = [1, 0, -1, 0], [0, 1, 0, -1]
J = [[u[i]*v[j]-v[i]*u[j] for j in I] for i in I]
J2 = [row[:] for row in J]
J2[0][1] += 1
J2[1][0] -= 1
assert mul(J2, U) != mul(U, J2)
D = [1, -1, 1, -1]
f = [[D[j]*(-1 if i == j == 0 else 1) for j in I] for i in I]
A = [[S[i][j]*f[i][j] for j in I] for i in I]
K = mul(list(zip(*A)), A)
L = scaled_difference(mul(S, S), K)
assert quadratic(D, L) < 0 and mul(U, K) != mul(K, U)
for b in [8, 9]:
    starts = (0, 3, 6)
    W, Z = (cycle(T, *([S]*b)) for T in (Id, U))
    assert W + Z < 3*Z  # the constant (even) reading violates the odd bound
    for mark in (J, J2):
        total = 0
        for s, t in ((0, 3), (0, 6), (3, 6)):
            factors = [mark if l in (s, t) else S for l in range(b)]
            plain, twisted = (cycle(T, *factors) for T in (Id, U))
            assert abs(twisted) <= -plain
            if mark == J:
                assert twisted == -plain > 0
            total -= 2*plain
        assert total <= 3*W
    # Enumerate paths directly. J_ij/S_ij and 1-B/4 have denominator dividing 4.
    z = odd2 = tilted = 0
    for x in product(I, repeat=b):
        y = x + ((x[0]+2) % 4,)
        wt = prod(S[i][j] for i, j in zip(x, y[1:]))
        z += wt
        odd = sum(4*J[y[s]][y[s+1]]//S[y[s]][y[s+1]] for s in starts)
        odd2 += wt*odd*odd
        tilted += wt*prod(4-f[y[s+1]][y[s]]*f[y[s+1]][y[s+2]] for s in starts)
    assert z == Z and odd2 <= 16*3*(W+Z)
    folded = cycle(U, L, S, L, S, L, *([S]*(b-8)))
    assert tilted == folded and tilted*4**4 <= 4**3*(4**4+1)*W
    wrong = scaled_difference(mul(S, S), mul(A, A))
    assert tilted != cycle(U, wrong, S, wrong, S, wrong, *([S]*(b-8)))
    print(f"b={b} W={W} Z={Z} 16*Z*E(sum odd)^2={odd2} 64*Z*E(tilt)={tilted}")
print("Seam sign reversal, noncommuting marks, negative tilt direction and missing-adjoint control detected.")

# Crossing at z=0 with tangent endpoints p,q. Reflection interchanges low,high.
def reflect(x):
    return x[1], x[0]


def conjugate(x):
    return (x[0], -x[1], -x[2], -x[3])


def quat(x, y):
    a, b, c, d = x
    e, f0, g, h = y
    return (a*e-b*f0-c*g-d*h, a*f0+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f0, a*h+b*g-c*f0+d*e)


lo, hi = (0, 1), (1, 0)
p, q = (1, 1), (0, 0)
links = {(p, lo): (1, 2, 2, 4), (lo, q): (2, 4, 2, 1),
         (p, hi): (2, 1, 4, 2), (hi, q): (4, 2, 1, 2)}
assert all(sum(x*x for x in a) == 25 for a in links.values())


def edge(i, j):
    return links[i, j] if (i, j) in links else conjugate(links[j, i])


def path(i, j, k):
    return quat(edge(i, j), edge(j, k))


u, v = path(p, lo, q), path(p, hi, q)
assert path(*map(reflect, (p, lo, q))) == v
assert path(*map(reflect, (p, hi, q))) == u
loop = quat(u, path(q, hi, p))[0]
assert loop == sum(a*b for a, b in zip(u, v))
assert loop != quat(u, v)[0]
print(f"Ordered endpoints retained, half trace {loop}/625; reversing one path changes it.")
