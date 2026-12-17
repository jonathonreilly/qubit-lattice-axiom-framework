"""SF40 finite algebra and scale diagnostics. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import prod


def add(*args):
    return tuple(map(sum, zip(*args)))


def mul(a, b):
    t, x, y, z = a
    u, v, w, s = b
    return (t*u-x*v-y*w-z*s, t*v+x*u+y*s-z*w,
            t*w+y*u+z*v-x*s, t*s+z*u+x*w-y*v)


def times(c, a):
    return tuple(c*x for x in a)


def inv(a):
    return (a[0], -a[1], -a[2], -a[3])


def adj(a, b):
    return mul(mul(a, b), inv(a))


def bracket(a, b):
    return add(mul(a, b), times(-1, mul(b, a)))


one, zero = (1, 0, 0, 0), (0, 0, 0, 0)
colors = [tuple(int(i == k) for i in range(4)) for k in range(1, 4)]


def link(e):
    x, y, axis = e
    u, v, w = x+1, y+1, axis+1
    n = u*u+v*v+w*w
    q = (F(1-n, 1+n), F(2*u, 1+n), F(2*v, 1+n), F(2*w, 1+n))
    assert mul(q, inv(q)) == one
    return q


def h(e):
    x, y, a = e
    return F(3*x-2*y+7*a+1, 17)


def path(dirs):
    x, y = 0, 0
    out = []
    for c in dirs:
        axis = 0 if c in "EW" else 1
        sign = 1 if c in "EN" else -1
        x1 = x + (axis == 0)*sign
        y1 = y + (axis == 1)*sign
        out.append(((min(x,x1), min(y,y1), axis), sign))
        x, y = x1, y1
    return out


def tree(x, y):
    return path("N"*y + "E"*x)


def value(word):
    a = one
    for e, sign in word:
        a = mul(a, link(e) if sign > 0 else inv(link(e)))
    return a


def graded(word, color):
    """Direct product differentiation, before rotating the insertion."""
    a, da = one, zero
    for e, sign in word:
        u = link(e)
        du = times(h(e), mul(adj(inv(value(tree(*e[:2]))), color), u))
        if sign < 0:
            u, du = inv(u), inv(du)
        a, da = mul(a, u), add(mul(da, u), mul(a, du))
    return a, da


def direct(word, inner, c):
    q, dq = graded(word, c)
    p, dp = graded(inner, c)
    u = mul(q, inv(p))
    du = add(mul(dq, inv(p)), mul(q, inv(dp)))
    return add(mul(mul(du, c), inv(u)), mul(mul(u, c), inv(du)))


def suffix(word, inner, corrected=True):
    out = zero
    for k, (e, sign) in enumerate(word):
        j = k + int(sign < 0 and corrected)
        prefix, tail = value(word[:j]), value(word[j:])
        loop = mul(tail, mul(inv(value(inner)), value(tree(*e[:2]))))
        psi = add(*(bracket(c, adj(loop, c)) for c in colors))
        out = add(out, times(sign*h(e), adj(prefix, psi)))
    return out


inner = tree(2, 2)
outer = path("EEENWN")
raw = add(*(direct(outer, inner, c) for c in colors))
assert raw != zero and raw == suffix(outer, inner)
assert raw != suffix(outer, inner, corrected=False)
u = value(outer)
for c in colors:
    assert add(adj(u, c), times(-1, adj(inv(u), c))) == times(2*u[0], bracket(u, c))
print("Exact quaternion derivative and cross term agree. Wrong reverse prefix fails.")


def visits_center(N, center, d):
    # Project to a moving coordinate and an endpoint-far coordinate.
    # If they coincide, any other coordinate can serve as the second.
    for x, y in product(range(N), repeat=2):
        if max(abs(x-center), abs(y-center)) < d:
            continue
        start = [0, 0]
        for k in range(N.bit_length()-2, -1, -1):
            step = 1 << k
            for a, z in enumerate((x, y)):
                if z & step:
                    if (abs(start[1-a]-center) <= d//16 and
                            start[a] <= center+d//16 and start[a]+step >= center-d//16):
                        return True
                    start[a] += step
    return False


for d in (16, 32):
    assert not visits_center(128, 128//3, d)
    assert visits_center(128, 64, d)
# Constant-run excursion, with an insertion a unit from the endpoint.
excursion = path("E"*20+"N"*20+"W"*20+"S"*19)
assert excursion[0][0][:2] == (0, 0) and len(excursion) == 79
print("Projected 128-grid support separation holds at d=16,32. Seam offset fails.")
print("Four runs can have suffix length 79 one step from the endpoint.")


def powers(a):
    t, l, d, j, g = F(5, 6), F(1, 5), F(1, 2), F(1, 3), F(3, 4)
    b, r = g-a, 3-2*a
    costs = {
        "short": 2-2*a, "long": 3+2*t-4*a, "mixed": 2+t-3*a,
        "bracket": 2+2*t-3*a, "curl": 1+2*g-2*a, "transport": 2+3*t-4*a,
        "suffix": r+max(-3*d/2,d/2-a,-2+2*d,-a),
        "third": r+max(g-2+3*d/2,d-1,b,3*d/2-a,-2+2*d),
        "real": r+d-a, "ext_grad": r+t+3*l-2,
        "path_short": 1-2*a, "path_grad": b+1+2*t-2*a,
        "path_face": 2*b+2*t-a, "path_curl": b+max(0,3*t/2-a),
        "path_third": max(2+j-2*a,3*j/2-a/2),
        "row": F(1,2)+max(b,F(1,2)-a,1+b-a),
        "cubic": r+max(-1,b), "direct": 1-a,
    }
    for name, radius in (("ext",d), ("path",j)):
        e = max(a-2*t,-a/3,-radius,t-a)
        if name == "ext":
            costs[name] = r+e+max(-l/2,g-1,3*l/2-a,-l,l-a)
        else:
            costs[name] = 2+b-a+max(e,radius-a)
    return costs


lo, hi = F(5,4), F(27,20)
for a in (lo, lo+F(1,1000), hi):
    v = powers(a)
    assert max(v.values()) <= 0
    if a > lo:
        assert max(v.values()) < 0
    print("a =", a, "largest normalized exponent", max(v.values()),
          "at", ", ".join(k for k in v if v[k] == max(v.values())))
assert powers(lo)["path_third"] == -F(1,8)
assert powers(lo)["curl"] == 0 and max(powers(lo-F(1,1000)).values()) > 0
assert F(5,2)+2*F(5,6)-3*lo > 0  # using full HS on mixed product
assert 3-lo-2*F(5,6) > 0         # deleting the whole exterior by norm
print("Full HS on mixed product and absolute exterior deletion both fail near 5/4.")

# Positive two-particle control: the filter vanishes on P_3=0 only in this pair.
for p, q, survives in [((1,2,3), (2,3,4), True), ((1,2,3), (2,3,-3), False)]:
    weight = prod(x[2]**6*(x[0]**2+x[1]**2) for x in (p,q))
    filt = prod((x+y)**4 for x, y in zip(p,q))
    assert (weight*filt > 0) == survives
    assert prod((2*x+2*y)**4 for x,y in zip(p,q)) == (1<<12)*filt
assert 2*(4+6)+12+2 == 34
print("Spatial leading filter has degree 12 and kills opposite third momenta.")
