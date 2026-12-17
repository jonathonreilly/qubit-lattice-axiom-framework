"""Power arithmetic, d^2 on overlapping hats and an ordered matrix insertion.

No Wilson samples. All three controls are finite and use exact arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations, product


def powers():
    # Exponents are powers of lambda. All maxima rise in m.
    a, ell, s, u, eps = map(F, ('.82', '.60', '.49', '.50', '.165'))
    xmax = F('1.004')
    assert a * F(6, 5) < 1 and 2 * s < 1 and s + u < 1
    assert F('.83') - 1 < -eps and 2 * a < 24 * eps
    U = max(s + u - 1, 2 * a + s - 2, 2 * a - s - 1)
    assert U == F('.15')
    E = U - eps
    assert E < 0
    reference = a/2 - 1
    true = {
        'reference': reference,
        'coarse harmonic': U + a - ell - 1,
        'coarse remainder': E + max(a/2, a - ell) - 1,
        'Taylor face': 2 * U - 1,
        'fine harmonic': 2 * U + ell - a - 1,
        'fine remainder': U + E + ell/2 - 1,
    }
    for k, v in true.items():
        print(k, v)
    patch = max(true.values())
    assert patch == F('-.565')
    closed = 3 * (xmax - a) + max(patch, a/2 - 1, a - F(7, 5))
    changed = 2 * (xmax - a) + max(patch, xmax/2 - 1, xmax - F(7, 5))
    no_split = 3 * (1 - a) + a/2 + 2 * U - 1
    no_seam = 3 * (1 - a) + 1 - F(7, 5)
    assert max(closed, changed) < 0 < min(no_split, no_seam)
    print('closed, changed at upper endpoint', closed, changed)
    print('unsplit Taylor, full seam at m=lambda', no_split, no_seam)


def cochains():
    # Periodic 4-lattice. A deterministic edge field and 3-form, with hats on
    # the even subgrid. Each pair of incident translations is computed anew.
    side = 4
    dirs = range(4)
    vertices = list(product(range(side), repeat=4))
    def shift(x, a, s=1):
        return tuple((v + s * (i == a)) % side for i, v in enumerate(x))
    def A(x, a):
        return ((a + 3) * (x[(a+1)%4]+1)**2 + sum(x)**3 + a*x[1]) % 19
    def dA(x, axes):
        a, b = axes
        return A(shift(x, a), b) - A(x, b) - A(shift(x, b), a) + A(x, a)
    def l(x, axes):
        return (sum((a+1)*(x[a]+2)**2 for a in axes) + 2*x[2]) % 23
    def hat(x, c):
        out = 1
        for y, z in zip(x, c):
            out *= 2 - min((y-z)%side, (z-y)%side)
        return out
    cells = list(product((0, 2), repeat=4))
    assert all(sum(hat(x, c) for c in cells) == 16 for x in vertices)
    full = {(x, ab): dA(x, ab) for x in vertices for ab in combinations(dirs, 2)}
    def test(c, omit):
        total = 0
        for (x, ab), curl in full.items():
            for j in dirs:
                if j in ab:
                    continue
                tri = tuple(sorted((*ab, j)))
                below = shift(x, j, -1)
                sign = (-1)**tri.index(j)
                prev = hat(x if omit else below, c)
                total += sign * curl * (prev*l(below, tri) - hat(x, c)*l(x, tri))
        return total
    good = [test(c, False) for c in cells]
    bad = [test(c, True) for c in cells]
    assert not any(good) and any(bad) and sum(bad) == 0
    print('largest absolute patch pairing, with and without differentiated hat',
          max(map(abs, good)), max(map(abs, bad)))


def ordered():
    # Coefficient of t*u in a common prefix and two different suffixes.
    # Use cyclic rotations and skew matrices, without numerical differentiation.
    I = ((1,0,0),(0,1,0),(0,0,1))
    R = ((0,0,1),(1,0,0),(0,1,0))
    S = ((1,0,0),(0,0,-1),(0,1,0))
    X = ((0,0,0),(0,0,-1),(0,1,0))
    Y = ((0,0,1),(0,0,0),(-1,0,0))
    def mul(a, b):
        return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b))
                     for row in a)
    def add(a, b, s=1):
        return tuple(tuple(x+s*y for x,y in zip(r,t)) for r,t in zip(a,b))
    def prod(*ms):
        a = I
        for b in ms:
            a = mul(a,b)
        return a
    def value(t, u):
        p = prod(add(I,X,t), R, add(I,Y,u), S)
        return add(prod(p,R), prod(p,S), -2)
    raw = add(add(value(1,1), value(1,0),-1), add(value(0,1), value(0,0),-1),-1)
    subtree = value(0,0)
    transported = prod(R,Y,tuple(zip(*R)))
    correct = prod(X,transported,subtree)
    reversed_order = prod(transported,X,subtree)
    assert correct == raw and reversed_order != raw
    print('ordered subtree insertion', raw)


if __name__ == '__main__':
    powers()
    cochains()
    ordered()
