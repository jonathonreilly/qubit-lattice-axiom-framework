"""WS261. Exact local controls for the common tree and entropy estimate."""
from fractions import Fraction as Q
from itertools import product
import random

one = (1, 0, 0, 0)

def mul(p, q):
    a, b, c, d = p
    w, x, y, z = q
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)

def inv(q):
    return (q[0], -q[1], -q[2], -q[3])

def step(x, k, sign=1):
    return tuple(t+sign*(j==k) for j,t in enumerate(x))

def word(*factors):
    value = one
    for q in factors:
        value = mul(value, q)
    return value

def tree():
    rng = random.Random(61)
    half = [Q(1, 2), -Q(1, 2)]
    units = list(product(half, repeat=4)) + [one]
    links = {(x,j):rng.choice(units)
             for x in product(range(-2,3), repeat=3)
             for j in range(3) if x[j]<2}

    def frame(x):
        q = one
        p = (0, 0, 0)
        for j,a in enumerate(x):
            while p[j] != a:
                if a > 0:
                    q = mul(q, links[p,j])
                    p = step(p,j)
                else:
                    p = step(p,j,-1)
                    q = mul(q, inv(links[p,j]))
        return q

    def face(x,j,k):
        g = frame(x)
        return word(g,links[x,j],links[step(x,j),k],
                    inv(links[step(x,k),j]),inv(links[x,k]),inv(g))

    caught = [False, False]
    for (x,j),q in links.items():
        y = x
        factors = []
        for k in reversed(range(j+1,3)):
            while y[k] != 0:
                if y[k] > 0:
                    y = step(y,k,-1)
                    factors.append(inv(face(y,j,k)))
                else:
                    factors.append(face(y,j,k))
                    y = step(y,k)
        actual = word(frame(x),q,inv(frame(step(x,j))))
        assert word(*factors) == actual
        caught[0] |= word(*reversed(factors)) != actual
        caught[1] |= word(*map(inv,factors)) != actual
    assert all(caught)

def real_part():
    for x in range(-8,9):
        t = Q(x,8)
        imag2 = 1-t*t
        chord2 = 2*(1-t)
        assert t-1 == -imag2/2-chord2**2/8
        assert (t == 1) == (t-1 == -imag2/2)

def entropy():
    for b in (2, 3, 17, 100000):
        for k in range(40):
            y = Q(k,b)
            for l in (Q(1,b), Q(1,2), Q(1)):
                # e=y^2. Check both implication and a false stronger cutoff.
                if y*y <= (l+y)/b:
                    assert y*y <= 3*l/b
    assert Q(3,2)**2 <= 1+Q(3,2) and Q(3,2)**2 > 1

if __name__ == "__main__":
    tree()
    real_part()
    entropy()
    print("WS261: ordered strips, fourth correction and absorption passed")
