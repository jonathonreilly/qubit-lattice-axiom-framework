"""TC289 finite algebra controls. Run with Python 3. No Wilson extrapolation."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt


def mul(A, B):
    return [[sum(x * y for x, y in zip(a, b)) for b in zip(*B)] for a in A]


def power(A, d):
    out = A
    for _ in range(d - 1):
        out = mul(out, A)
    return out


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def shifted(A, g):
    return A[g:] + A[:g]


def diagonal(vals):
    return [[v * (j == i) for j in range(len(vals))] for i, v in enumerate(vals)]


def check_slices():
    # An exact noncommuting four-layer example. T=L^2, U_g a cyclic shift.
    L = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
    T = mul(L, L)
    marks = [(1, 2, 5), (4, 2, 1), (2, 1, 4), (3, 6, 1)]
    As = [mul(mul(L, diagonal(m)), L) for m in marks]
    assert mul(As[0], As[1]) != mul(As[1], As[0])
    A = mul(mul(As[0], As[1]), mul(As[2], As[3]))
    traces = []
    for g in range(3):
        # Sum paths with the actual twisted last edge and marks on the raw rows.
        value = unmarked = count_mgf = expansion = 0
        for rows in product(range(3), repeat=4):
            tail = rows[1:] + ((rows[0] + g) % 3,)
            base = prod(T[i][j] for i, j in zip(rows, tail))
            unmarked += base
            value += base * prod(m[i] for i, m in zip(rows, marks))
            flags = [int(m[i] >= 4) for i, m in zip(rows, marks)]
            count_mgf += base * 2 ** sum(flags)
            expansion += base * sum(
                prod(f for f, b in zip(flags, bits) if b)
                for bits in product(range(2), repeat=4)
            )
        assert count_mgf == expansion
        assert value == tr(shifted(A, -g))
        if g:
            assert value != tr(shifted(A, g))  # defect in seam orientation
        assert value ** 4 <= prod(tr(power(a, 4)) for a in As)
        traces.append(unmarked)
    assert len(set(traces)) > 1
    # A common relative shift weights by the square, not the first power.
    assert sum(x**2 for x in traces) * 3 > sum(traces)**2
    # With non-PSD layers traces of powers cannot replace Schatten norms.
    X, Y = [[0, 1], [0, 0]], [[0, 0], [1, 0]]
    assert tr(power(mul(X, Y), 2))**4 > tr(power(X, 4))**2 * tr(power(Y, 4))**2
    return tuple(traces)


def check_omission():
    r = F(9, 10)
    parity = (1, -1, -1, 1)
    kernel = [[1 + r * x * y for y in parity] for x in parity]
    full = norm = 0
    coarse = {}
    for x, u, y, v in product(range(4), repeat=4):
        direct = kernel[x][y] * kernel[u][v]
        crossed = kernel[x][v] * kernel[u][y]
        full += direct * crossed
        norm += direct**2
        c = coarse.setdefault((x, u, y // 2, v // 2), [0, 0])
        c[0] += direct**2
        c[1] += crossed**2
    assert all(a == b for a, b in coarse.values())
    assert full / norm == (1 + r**4) / (1 + r**2)**2
    z = (11 + 4 * full / norm) / 15
    assert z < F(9, 10)
    return z


def check_matching():
    # Eight cyclic sites and one star. Use r=1/4 for exact small matrices.
    V, r = 8, F(1, 4)
    star = V
    def matrix(scale):
        def entry(i, j):
            if i == j == star:
                return V * scale**2
            if star in (i, j):
                # Here xi=V*scale**2, giving precisely r*sqrt(xi/V).
                return scale*r
            return r*((i == j) + F(1, V))
        return [[entry(i, j) for j in range(V+1)] for i in range(V+1)]
    A, B = matrix(F(1, 3)), matrix(F(3, 8))
    def shift(i, g):
        return i if i == star else (i + g) % V
    def odds(M, i, j, u, v, g, h):
        return M[i][shift(v, g)]*M[u][shift(j, h)]/(M[i][j]*M[u][v])
    for i, j, u, v in product(range(V+1), repeat=4):
        for g, h in ((1, 1), (3, 6)):
            assert odds(A, i, j, u, v, g, h) == odds(B, i, j, u, v, g, h)
    assert A[star][star] != B[star][star]
    B[star][star] += F(1, 100)
    assert odds(A, star, star, 0, 0, 3, 6) != odds(B, star, star, 0, 0, 3, 6)


def check_scale():
    for n in (16, 128, 2048, 32768):
        V = n**3
        r = 1/(sqrt(3)*(V-1)**.25)
        def block(x):
            return [[x, r*sqrt(x)], [r*sqrt(x), 2*r]]
        def margin(x):
            K = block(x)
            h = tr(power(K, 2))
            s = h*h + (V-1)*r**4
            return (8*tr(power(K, 4))+22*h*h)/s - 27
        def law(x):
            # Root law grouped by number of fixed-state endpoints.
            K = block(x)
            weights = (K[1][1]**2 + (V-1)*r*r, 2*K[0][1]**2, K[0][0]**2)
            return [a/sum(weights) for a in weights]
        lo, hi = .75, 1.25
        assert margin(lo) < 0 < margin(hi)
        for _ in range(52):
            mid = (lo + hi)/2
            if margin(mid) > 0:
                hi = mid
            else:
                lo = mid
        for eps in (1/12, 1/100, 1/1000, 1/10000):
            a, b = mid-2*eps, mid+2*eps
            assert .75 < a < b < 1.25
            assert margin(a) < -10*eps and margin(b) > 10*eps
            for x in (a, b):
                assert (x-r)*r > r*r*x and x > r
            p, q = law(a), law(b)
            # chi-square is an upper bound on relative entropy.
            chi = sum((x-y)**2/y for x, y in zip(p, q))
            assert 1 < chi*sqrt(V)/eps**2 < 300


if __name__ == '__main__':
    print('twisted traces', check_slices())
    print('parity full affinity', check_omission(), 'coarse', 1)
    check_matching()
    check_scale()
    print('assignment invariance, separated signs and root divergence checked')


def check_skew_cycles():
    # A small skew torus. Positive time wrap adds s to spatial coordinates.
    n, t, s = 8, 2, (3, 2, 1)
    sites = list(product(range(t), range(n), range(n), range(n)))
    def move(x, i, sign=1):
        y = list(x)
        y[i] += sign
        wrap, y[0] = divmod(y[0], t)
        for j in range(1, 4):
            y[j] = (y[j] + wrap*s[j-1]) % n
        return tuple(y)
    def period(face):
        # Return all three elementary electric seam cochains as one bitmask.
        x, i, j = face
        return (1 << (j-1)) if i == 0 and x[0] == t-1 and x[j] == n-1 else 0
    def sweep(origin, i):
        x, faces = origin, set()
        path = [(0, 1)]*t
        for j in range(1, 4):
            path += [(j, -1)]*s[j-1]
        for j, sign in path:
            y = move(x, j, sign)
            z = x if sign > 0 else y
            if j != i:
                for _ in range(n):
                    faces.symmetric_difference_update([(z, min(i,j), max(i,j))])
                    z = move(z, i)
            x = y
        assert x == origin
        return faces
    for x in sites:
        for i in range(4):
            a, b, c = [j for j in range(4) if j != i]
            value = 0
            for j, k, h in ((a,b,c), (a,c,b), (b,c,a)):
                value ^= period((x,j,k)) ^ period((move(x,h),j,k))
            assert value == 0
    for i in range(1, 4):
        visits = {}
        for x in sites:
            faces = sweep(x, i)
            value = 0
            for face in faces:
                value ^= period(face)
                visits[face] = visits.get(face, 0) + 1
            assert value == 1 << (i-1)
            if x == sites[0]:
                edges = set()
                for z, j, k in faces:
                    edges.symmetric_difference_update([(z,j), (z,k),
                        (move(z,k),j), (move(z,j),k)])
                assert not edges
                defect = next(f for f in faces if period(f))
                assert (value ^ period(defect)) == 0
        assert max(visits.values()) <= n*(t+3*n//2)


if __name__ == '__main__':
    check_skew_cycles()
    print('skew seam cochains and all translated winding pairings verified')

def check_false_gluings():
    n = 5
    vertices = list(product(range(n),repeat=3))
    def plus(x,y):
        return tuple((a+b)%n for a,b in zip(x,y))
    e = (1,0,0)
    for shift in vertices[1:]:
        kept = 0
        seen = set()
        for x in vertices:
            y = plus(x, shift)
            marked = (x,plus(x,e),y,plus(y,e))
            assert any(marked.count(v)==1 for v in marked)
            if seen.isdisjoint(marked):
                seen.update(marked)
                kept += 1
        assert 16*kept >= len(vertices)
    assert F(25,81) < F(3,4)
    assert len(vertices)*F(1,64) <= F(kept,4)


if __name__ == '__main__':
    check_false_gluings()
    print('false gluing packings and unmatched vertices verified')
