"""TH120. Exact finite transfer and quaternion tests, plus a scalar Gaussian check."""
from fractions import Fraction as F
from itertools import product
from math import erf, exp, isqrt, log, prod, sqrt


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def act(a, x):
    return tuple(dot(row, x) for row in a)


def mul(a, b):
    return tuple(tuple(dot(row, col) for col in zip(*b)) for row in a)


def power(a, n):
    z = ((1, 0), (0, 1))
    for _ in range(n):
        z = mul(z, a)
    return z


def trace(a):
    return a[0][0] + a[1][1]


def norm_le(a, x):
    # Two principal minors and the determinant of xI - A.
    d, e = x - a[0][0], x - a[1][1]
    return min(d, e) >= 0 and d * e >= a[0][1] ** 2


def sqrt_up(x):
    n = 10**18
    t = isqrt((x.numerator * n * n) // x.denominator)
    return F(t + 1, n)


def run(u, z, length):
    assert dot(u, u) == 1
    b = tuple(tuple((1-z)*v*w + (z if i == j else 0)
                    for j, w in enumerate(u)) for i, v in enumerate(u))
    # Split one auxiliary state into two positive rows. They can be tested separately.
    b = (b[0], tuple(F(3,5)*x for x in b[1]), tuple(F(4,5)*x for x in b[1]))
    r = z*z
    step = mul(tuple(zip(*b)), b)
    assert act(step, u) == u
    assert trace(step) == 1 + r
    k = power(step, length)
    heat = trace(mul(k, k))
    assert heat == 1 + r ** (2*length)
    all_paths = []
    for path in product(range(2), repeat=length+1):
        x, y = path[0], path[-1]
        edges = tuple(zip(path, path[1:]))
        w = prod(step[i][j] for i,j in edges)
        all_paths.append((x,y,edges,w*k[x][y]/heat))
    assert sum(p[3] for p in all_paths) == 1

    # (3) including indicators and nonconstant two-sided boundary vectors.
    vectors = [(F(1), F(0)), (F(0), F(1)), u, (F(5,13), F(12,13))]
    for f in vectors:
        bf = dot(f, act(k,f))
        for j in (1,2):
            value = sum(p*(heat*f[x]*f[y]/(bf*k[x][y]))**j
                        for x,y,_,p in all_paths)
            assert value == (1 if j == 1 else heat/bf**2)

    # (8) at every cut. Keep the exact cross square and round roots up.
    def mid(f, i):
        left = act(b, act(power(step, i), f))
        right = act(b, act(power(step, length-1-i), f))
        return tuple(x*y/dot(f, act(k,f)) for x,y in zip(left,right))
    for f,g in product(vectors, repeat=2):
        d2 = dot(f, act(k,g))**2 / (dot(f, act(k,f))*dot(g, act(k,g)))
        for i in range(length):
            l, m = mid(f,i), mid(g,i)
            assert sum(l) == sum(m) == 1
            assert sum(sqrt_up(a*c) for a,c in zip(l,m))**2 <= d2 + F(1,10**15)

    # Rational thresholds bracket 1/e. Test the same two inequalities at each.
    scores = {}
    for mask in range(1,7):
        selected = tuple(row for i,row in enumerate(b) if mask >> i & 1)
        a = mul(tuple(zip(*selected)), selected)
        y_products = []
        for _,_,edges,p in all_paths:
            # Each private auxiliary draw uses its own conditional probability.
            terms = tuple(a[i][j]/step[i][j] for i,j in edges)
            y_products.append((prod(terms), min(terms), p))
        marked = sum(p*y for y,_,p in y_products)
        assert marked*heat == trace(mul(power(a,length), k))
        assert marked < sum(p*shared for _,shared,p in y_products)
        scores[mask] = (a, marked,
                        {c:sum(p for y,_,p in y_products if y>=c)
                         for c in (F(1,3), F(3,8))})
    pairs = [(scores[m],scores[7-m]) for m in range(1,4)]
    # Upper in (1), and lower using the unsplit versus split auxiliary labels.
    assert all(any(norm_le(s[0],(1+r)/2) for s in pair) for pair in pairs)
    for m in (1,6):
        assert trace(scores[m][0]) >= r  # These two effects have rank one.
    U = heat*max(min(s[1] for s in pair) for pair in pairs)
    assert r**(2*length) <= U <= trace(k)*((1+r)/2)**length
    for c in (F(1,3), F(3,8)):
        T = heat*max(min(s[2][c] for s in pair) for pair in pairs)
        assert (max(0,r**length-c)/(1-c))**2 <= T <= trace(k)*((1+r)/2)**length/c


def quat(a,b):
    w,x,y,z = a
    p,q,r,s = b
    return (w*p-x*q-y*r-z*s, w*q+x*p+y*s-z*r,
            w*r-x*s+y*p+z*q, w*s+x*r-y*q+z*p)


def orbit_covariance():
    # Q8 has the same required vector moments as Haar in the argument for (5).
    group = [tuple(sign * (i == j) for i in range(4))
             for j in range(4) for sign in (-1,1)]
    edges = [(0,1), (1,2), (2,0)]
    delta = [(1,2,3,4),(-3,4,-5,1),(0,1,2,-2)]
    moments = [[0]*12 for _ in range(12)]
    for g in product(group, repeat=3):
        out = ()
        for (v,w),d in zip(edges,delta):
            h = g[w]
            out += quat(quat(g[v],d),(h[0],-h[1],-h[2],-h[3]))
        for i,j in product(range(12),repeat=2):
            moments[i][j] += out[i]*out[j]
    for i,j in product(range(12),repeat=2):
        d = delta[i//4]
        assert moments[i][j] == (8**3//4*dot(d,d) if i==j else 0)


if __name__ == "__main__":
    for u in ((F(3,5),F(4,5)), (F(400,40001), F(39999,40001))):
        for z in (F(1,2), F(29,30), F(999999,1000000)):
            for length in (4,6):
                run(u,z,length)
    orbit_covariance()
    for length in (8,64,256):
        a = 2.0
        h = (1 + erf(sqrt(2)*a))/2
        assert -length*log(h) < 1
        assert exp(-(2*a)**2/2) <= 2*sqrt(h*(1-h))
        assert (2*a)**2 >= log(length/4)
    print("TH120 two tails, open bridge, private decisions, projected affinity and gauge moments pass")
