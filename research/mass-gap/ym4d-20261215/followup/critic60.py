"""Finite controls for CR60. Python 3, standard library. No Wilson quadrature."""
from fractions import Fraction as Fr
from itertools import product
from math import cosh, exp, log, sinh, sqrt


def exchange(q):
    # Enumeration on two assignments, without the matrix-power formula.
    def pair(x, y):
        return (1 + q*x*y) / 4
    overlap = affinity = 0
    for x, y, u, z in product((-1, 1), repeat=4):
        left = pair(x, y)*pair(u, z)
        right = pair(x, z)*pair(u, y)
        affinity += sqrt(left*right)
        overlap += min(left, right)
    assert overlap <= affinity + 1e-14
    assert abs(affinity - (1-q*q/2)) < 1e-14
    assert abs(affinity - (1-q*q/4)) > 1e-6
    return affinity


def profile():
    # Two coordinates with unequal masses. Build the pair law and enumerate
    # all nonempty proper events. Check layer-cake against every compression.
    states = list(product(range(2), repeat=2))
    def pi(x):
        return (1 if x[0] else 7)/Fr(16)
    def step(x, y):
        a = Fr(2, 5)*(x[0] == y[0]) + Fr(3, 5)*2*pi(y)
        b = Fr(1, 4)*(x[1] == y[1]) + Fr(3, 8)
        return a*b
    T = [[step(x, y) for y in states] for x in states]
    w = [pi(x) for x in states]
    assert sum(w) == 1 and all(sum(row) == 1 for row in T)
    assert all(T[i][j]*w[i] == T[j][i]*w[j] for i, j in product(range(4), repeat=2))
    def matmul(A, B):
        return [[sum(a*b for a, b in zip(row, col)) for col in zip(*B)] for row in A]
    events = [[i for i in range(4) if mask >> i & 1] for mask in range(1, 15)]
    def mass(A):
        return sum(w[i] for i in A)
    def stay(A, Q):
        return sum(w[i]*Q[i][j] for i in A for j in A)/mass(A)
    def eigen(A):
        # Only events of size <=2 are tested.
        i = A[0]
        if len(A) == 1:
            return float(T[i][i])
        assert len(A) == 2
        j = A[1]
        return (float(T[i][i]+T[j][j]) +
                sqrt((T[i][i]-T[j][j])**2+4*T[i][j]*T[j][i]))/2
    Q = T
    for lag in range(1, 5):
        for p in (Fr(1, 16), Fr(1, 8), Fr(7, 16), Fr(1, 2)):
            allowed = [A for A in events if mass(A) <= p]
            z = max(stay(A, Q) for A in allowed)
            s = max(eigen(A) for A in allowed)
            assert s**lag <= float(z)*(1-log(z))+1e-14
            if lag == 2 and p == Fr(1, 16):
                # Exits and re-entries rule out this reversed finite shortcut.
                assert z > s**2
                print(f"two steps, p=1/16, return={z}, restricted norm squared={s*s:.9f}")
        Q = matmul(Q, T)


def packet():
    # Normalize variance to one in the Gaussian control. Integrate over the
    # relative orientation cosine by a midpoint sum, with its curvature error.
    c = 0.6
    n = 4096
    result = sum(cosh(c*((2*j+1)/n-1)) for j in range(n))/n
    err = c*c*cosh(c)/(6*n*n)
    assert abs(result - sinh(c)/c) < err
    assert abs(result - cosh(c)) > err  # fixing the axes spuriously changes it
    print(f"Gaussian mark covariance at c=0.6, v=1: {exp(-1)*(sinh(c)/c-1):.9g}")


def bit():
    q = Fr(1, 64)
    for p in (Fr(1, 2), Fr(1, 128), Fr(1, 65536)):
        val = 1
        for lag in range(1, 9):
            val = (1-val)*(1-q)*p + val*(q+(1-q)*p)
            assert val == p+(1-p)*q**lag
    a = exchange(float(q))
    print(f"fair q=1/64, 2^18 coordinates, overlap upper={a**(2**18):.9g}")
    def late_return(t):
        # For t>=0 the discarded positive tail is <=2^-120.
        return exp(-t) + sum(exp(-t/l)*2**(-l) for l in range(1, 121))
    for t in (0, 16, 256):
        r = late_return(t+1)/late_return(t)
        assert 2**-120/late_return(t) < 1e-12
        print(f"wait={t:3} gapped={exp(-1):.8f} mixture={r:.8f}")


if __name__ == "__main__":
    profile()
    packet()
    bit()
