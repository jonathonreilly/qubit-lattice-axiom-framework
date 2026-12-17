"""Exact finite fault tests for MC47 only. Run with python3 mwcritic47.py."""
from fractions import Fraction as F


def rot(p, x):
    """Signed permutation action, indexed from one."""
    return tuple(x[i-1] if i > 0 else -x[-i-1] for i in p)


def inv(p):
    return tuple((p.index(i)+1) if i in p else -(p.index(-i)+1)
                 for i in range(1, 4))


R = [(1, 2, 3), (2, 3, 1), (-2, 1, 3), (-3, 2, 1), (1, -3, 2)]


def nested():
    """Leaf sum and separately grouped increments on a binary subtree."""
    depth = 4
    count = 2**depth
    X = [R[(3*j+1) % len(R)] for j in range(2*count)]
    edge = [R[(j*j+j+3) % len(R)] for j in range(2*count)]
    U = [R[0], R[0]]
    for j in range(2, 2*count):
        U.append(rot(U[j//2], edge[j]))
    # Unrotated packet values in the original ancestor frame.
    v = [(k**2+1, 7-k, 3*k+2) for k in range(2*count)]
    for j in reversed(range(1, count)):
        v[j] = tuple(a+b for a, b in zip(v[2*j], v[2*j+1]))
    raw = [sum(rot(X[k], rot(inv(U[k]), v[k]))[d]
               for k in range(count, 2*count)) for d in range(3)]

    def group(wrong):
        y = list(rot(X[1], v[1]))
        for j in range(2, 2*count):
            z = rot(inv(U[j]), v[j])
            lhs = rot(X[j], z)
            rhs = (rot(edge[j], rot(X[j//2], z)) if wrong
                   else rot(X[j//2], rot(edge[j], z)))
            for d in range(3):
                y[d] += lhs[d]-rhs[d]
        return y

    assert group(False) == raw != group(True)
    print("nested leaf sum", raw, "reversed factor", group(True))


def hats():
    """Single varying coordinate of a differentiated product hat."""
    def hat(i, x):
        return max(0, 7-abs(x-7*i))

    h = lambda x: x*x-11*x+1
    v = (1, -3, 7)
    direct, signed, wrong, absolute = 0, 0, 0, 0
    for z in range(21):
        w = (z*z+2) * (-1)**z
        p, q = R[2], R[1]
        direct += 7*w*(h(z+1)-h(z))*rot(p, rot(inv(q), v))[1]
        for i in range(4):
            g = R[(i+z) % len(R)]
            derivative = hat(i, z+1)*h(z+1)-hat(i, z)*h(z)
            l, r = rot(p, inv(g)), rot(q, inv(g))
            c = rot(l, rot(inv(r), v))[1]
            signed += w * derivative * c
            absolute += abs(w * derivative * c)
            wrong += w * derivative * rot(l, rot(r, v))[1]
    assert signed == direct != wrong and abs(signed) < absolute
    print("differentiated hats", signed, "lost transpose", wrong,
          "absolute", absolute)


def exponents(d, a, e):
    """Exponents as logarithms of prices before and after rescaling."""
    m, i, r = 1-e, F(1, 6), F(4, 3)-d
    n, t = r-m, 2*m/3
    err = 2*e+(i+m)/2-1
    bias = max(t/2, m-t, 2*i)-1
    raw = (2*i+err, (n+3*i+bias+err)/2, 2*n+bias,
           e+2*(n-i)+r/2-1, 5*n/2+i-1, 3*n-1)
    velocity = (n+m/2-1, 2*n-1, e+r/2-1)
    old_near = (n+3*i)/2+err+a
    old_velocity = e+n+r/2-1+2*a
    return max(max(raw)+a, max(velocity)+2*a), old_near, old_velocity


def powers():
    # Closed vertices. The tested maximum is convex, and an interior
    # negative witness rules out an identically zero affine branch.
    vertices = [(0, 0), (0, F(1, 100)), (1, F(1, 100)), (2, 0)]
    d = F(1, 100)
    costs = [exponents(d, d*x, d*y)[0] for x, y in vertices]
    assert max(costs + [exponents(F(0), 0, 0)[0]]) <= 0
    d = F(1, 125)
    price, unsplit, unfolded = exponents(d, 7*d/4, d/500)
    assert price < 0 < min(unsplit, unfolded)
    print("closed face maxima", *costs)
    print("interior", price, "unsplit pairs", unsplit,
          "uncombined velocity", unfolded)


if __name__ == "__main__":
    nested()
    hats()
    powers()
