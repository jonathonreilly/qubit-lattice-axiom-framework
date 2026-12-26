"""DS214 finite identities and adverse controls. Python standard library."""
from fractions import Fraction as Q
from itertools import combinations


def shift(word, t):
    return [(a+t, x, h, sharp) for a, x, h, sharp in word]


def reflect(word):
    return [(-a, x, h, not sharp) for a, x, h, sharp in word]


def insert(word, l, r, x, sharp):
    return [(l, x, 'h', sharp)] + shift(word, l+r)


def adjoint():
    p = [(1, 2, 'p', False), (4, -3, 'q', True)]
    q = [(3, -2, 'r', False)]
    l, r, x = 2, 5, -4
    lhs = sorted(reflect(q)+insert(p, l, r, x, False))
    def rhs(a, b, y):
        return sorted(shift(reflect(insert(q, a, b, y, True))+p, l+r))
    assert lhs == rhs(r, l, x)
    assert lhs != rhs(l, r, x)
    assert lhs != rhs(r, l, -x)


def analytic():
    # Kernel sum_k x^k y^k=1/(1-xy); arbitrary clustered nodes.
    z = Q(-1, 9)
    for n in range(1, 11):
        nodes = [Q(1, 2**(4+j)) for j in range(n)]
        coeff = []
        for i, a in enumerate(nodes):
            c = Q(-1)
            for j, b in enumerate(nodes):
                if i != j:
                    c *= (z-b)/(a-b)
            coeff.append(c)
        terms = list(zip(nodes, coeff))+[(z, Q(1))]
        assert all(sum(c*t**k for t,c in terms) == 0 for k in range(n))
        norm2 = sum(c*d/(1-x*y) for x,c in terms for y,d in terms)
        assert 0 < norm2 < 16*Q(2, 5)**(2*n)
    assert max(map(abs, coeff)) > 10**6


def columns():
    def passage(j, height, spacing):
        p = [(4, 0)]
        for col in range(j):
            sign = (-1)**col
            for _ in range(height):
                t,x = p[-1]
                p.append((t+sign,x))
            if col+1 < j:
                for _ in range(spacing):
                    t,x = p[-1]
                    p.append((t,x+1))
        return p
    def check(p):
        links = [(min(t,u), x) for (t,x),(u,_) in zip(p,p[1:]) if t != u]
        links += [(-t-1,x) for t,x in links]
        clear = all(t != u or abs(x-y)>1 for (t,x),(u,y) in combinations(links,2))
        return clear, len(links)
    for j in (3, 5, 7):
        p = passage(j, 11, 2)
        assert p[-1] == (15, 2*(j-1))
        assert check(p) == (True, 22*j)
        assert not check(passage(j, 11, 1))[0]
        assert passage(j+1, 11, 2)[-1][0] == 4


if __name__ == '__main__':
    for check in (adjoint, analytic, columns):
        check()
        print(check.__name__, 'ok')
