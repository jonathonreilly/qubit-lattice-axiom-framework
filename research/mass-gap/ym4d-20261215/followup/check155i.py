"""Small finite controls, no Wilson samples. Use Python 3 with NumPy and -B -W error."""
import os
import resource
import sys
from fractions import Fraction as F
from itertools import combinations, product

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS"):
    if os.getenv(name) != "1":
        raise RuntimeError("set " + name + "=1 before starting")
if not __debug__:
    raise RuntimeError("assertions required")
priority = os.getpriority(os.PRIO_PROCESS, 0)
if priority <= 0:
    raise RuntimeError("run with positive niceness")
print("nice", priority)
import numpy as np


def memory():
    n = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    n *= 1 if sys.platform == "darwin" else 1024
    if n > 1_000_000_000:
        raise MemoryError(n)
    return n


def fold():
    tested = broken = 0
    for j in (1, 2, 3, 5):
        for p in product(range(-j, j + 1), repeat=3):
            for k in range(j + 1):
                if k < j and max(map(abs, p)) < j:
                    continue
                t, x = F(k, j), tuple(F(i, j) for i in p)
                y = tuple(a / (1 + t) for a in x)
                r = max(map(abs, y))
                assert 0 <= (1 - r) / 2 <= F(1, 2)
                inv = 1 / max(F(1, 2), r) - 1
                assert inv == t and tuple((1 + inv) * a for a in y) == x
                if k == 0:
                    assert x == y and r == 1
                broken += 1 / max(F(1, 2), max(map(abs, x))) - 1 != t
                tested += 1
    assert broken > 0
    print("CF seam vertices", tested, "wrong denominator fails", broken)


def shift(x, i, a=1):
    return tuple(z + a * (k == i) for k, z in enumerate(x))


def boundary(x, axes):
    for k, i in enumerate(axes):
        sub = axes[:k] + axes[k + 1:]
        yield (shift(x, i), sub), (-1)**k
        yield (x, sub), -(-1)**k


def cells(lengths, dim):
    for axes in combinations(range(4), dim):
        for x in product(*(range(n + 1 - (i in axes)) for i, n in enumerate(lengths))):
            yield x, axes


def on_wall(cell, lengths):
    x, axes = cell
    return any(i not in axes and a in (0, lengths[i]) for i, a in enumerate(x))


def pivots(j):
    lens = (2 * j,) * 4
    unknown = set()
    forest = 0
    for edge in cells(lens, 1):
        x, (i,) = edge
        if on_wall(edge, lens) or (i != 3 and x[3] == j):
            continue
        if i == 3 and 0 < x[3] < 2*j-1:
            forest += 1
        else:
            unknown.add(edge)
    assert forest == (2*j-1)**3 * (2*j-2)
    count = len(unknown)
    chosen = set()

    def order(edge):
        x, (i,) = edge
        return i == 3, x[0] if i == 3 else abs(x[3] - j)

    for edge in sorted(unknown, key=order):
        x, (i,) = edge
        if i == 3:
            face = shift(x, 0, -1), (0, 3)
        else:
            face = (shift(x, 3, -1) if x[3] > j else x), (i, 3)
        assert face not in chosen and not on_wall(face, lens)
        assert {e for e, sign in boundary(*face)} & unknown == {edge}
        chosen.add(face)
        unknown.remove(edge)
    assert count == len(chosen) and not unknown
    memory()
    return count


def cuts():
    smallest = 1
    for w in (8, 32, 128):
        for k in range(9):
            n = 4*w*2**k
            good = sum(min(i % (64*w), -i % (64*w)) > 4*w for i in range(n+1, 2*n+1))
            smallest = min(smallest, F(good, n))
    assert smallest >= F(1, 2)
    for h in (1, 2, 5, 16):
        for b in range(8*h, 64*h+1):
            assert sum(min(i % (16*h), -i % (16*h)) > h
                       for i in range(b+1, 2*b+1)) >= b/2
        for k in range(5):
            assert (8*h*11**k) % (16*h) == 8*h
    print("RC pivots", [pivots(j) for j in range(1, 5)], "TC min fraction", smallest)


def pairs():
    # BC154i. Conditional product law given S=1 versus reuse of one path.
    for k in (4, 8, 16, 32):
        p = F(1, 2**k)
        joint = (p*(1-p), p)
        a = sum(joint)
        bias = sum(joint[i]*(i-p) for i in range(2))/a
        double = sum(joint[i]*joint[0]*(i-p)**2/a for i in range(2))
        single = joint[0]*p**2
        lhs = a*bias**2*(joint[0]/a)
        assert single < lhs <= double
        assert double/(p*(1-p)) > F(1, 4)
    print("TC two completions vs one", float(double/(p*(1-p))), float(single/(p*(1-p))))


def incidence(rows, cols):
    a = np.zeros((len(rows), len(cols)))
    for r, i in rows.items():
        for c, sign in boundary(*r):
            a[i, cols[c]] = sign
    return a


def field_check():
    lens = (2, 2, 2, 4)
    edge, face, cube = ({c: k for k, c in enumerate(cells(lens, d))} for d in (1, 2, 3))
    d, t = incidence(face, edge), incidence(cube, face)
    assert not np.any(t @ d)
    disk = lambda c: c[0][3] == 2 and 3 not in c[1]
    free = [i for e, i in edge.items() if not on_wall(e, lens) and not disk(e)]
    interior = [i for e, i in edge.items() if not on_wall(e, lens)]
    disk_faces = [i for f, i in face.items() if disk(f)]
    m = d[:, free]
    comp = lambda a: a - m @ np.linalg.lstsq(m, a, rcond=None)[0]
    rng = np.random.default_rng(155)
    p = np.zeros(len(edge))
    p[edge[((0, 1, 1, 2), (0,))]] = 1
    b = rng.normal(size=p.shape)
    b[[i for e, i in edge.items() if disk(e)]] = 0
    z, dp = d @ (b + p), d @ p
    v, w = comp(dp), comp(z-dp)
    reflected, wrong = w.copy(), w.copy()
    for (x, axes), k in face.items():
        if x[3] < 2:
            mixed = 3 in axes
            target = x[:3] + (4-x[3]-int(mixed),)
            a = w[face[(target, axes)]]
            reflected[k] = a if mixed else -a
            wrong[k] = -reflected[k]
    residual = max(np.linalg.norm(t @ reflected), np.linalg.norm(d[:, interior].T @ reflected),
                   np.linalg.norm(w[disk_faces]), abs(v@v - z@v + w@v))
    wrong_jump = np.linalg.norm(d[:, interior].T @ wrong)
    assert residual < 1e-10 and wrong_jump > 1e-2 and np.linalg.norm(dp-v) > 1e-2
    print("HC residual", residual, "wrong parity jump", wrong_jump)
    memory()

    # Direct SU(2) words in the two-dimensional complex representation.
    data = rng.normal(size=(len(edge), 3))
    u = rng.normal(size=data.shape)
    u /= np.linalg.norm(u)
    basis = np.array([[[1j, 0], [0, -1j]], [[0, 1], [-1, 0]], [[0, 1j], [1j, 0]]])
    lookup = np.array([[edge[(x, (i,))], edge[(shift(x, i), (j,))],
                        edge[(shift(x, j), (i,))], edge[(x, (j,))]] for x, (i, j) in face])

    def words(a):
        r = np.linalg.norm(a, axis=1)[:, None, None]
        links = np.cos(r)*np.eye(2) + np.sinc(r/np.pi)*np.einsum("ec,cij->eij", a, basis)
        a1, a2, a3, a4 = (links[ids] for ids in lookup.T)
        return (a1 @ a2) @ (a4 @ a3).conj().transpose(0, 2, 1)

    def action(a):
        return np.sum(abs(words(a) - np.eye(2))**2)/4

    def errors(a):
        f = (np.einsum("fij,cij->fc", words(a), basis.conj())/2).real
        h = 1e-6
        deriv = (action(a+h*u)-action(a-h*u))/(2*h)
        return np.array([np.linalg.norm(t @ f), abs(deriv - np.sum(f*(d@u)))])

    ratio = errors(data/100)/errors(data/200)
    assert np.all((ratio > 3.3) & (ratio < 4.7)), ratio
    print("EP Bianchi and derivative error ratios", ratio)


def green():
    # Periodic 4D de Rham identity with the zero mode deliberately retained.
    n = 7
    axes = tuple(range(4))
    pairs = list(combinations(axes, 2))
    triples = list(combinations(axes, 3))
    test = np.zeros((len(pairs),) + (n,)*4)
    test[0, 0, 0, 0, 0] = 1
    symbol = sum(4*np.sin(np.pi*m/n)**2 for m in np.indices((n,)*4))
    symbol[0, 0, 0, 0] = 1
    g = np.fft.ifftn(1/symbol).real
    g -= 1/n**4
    potential = test.copy()
    potential[0] = g

    def incidence_map(data, low, high, adjoint=False):
        out = np.zeros((len(low if adjoint else high),) + (n,)*4)
        for i, cell in enumerate(high):
            for k, axis in enumerate(cell):
                j = low.index(cell[:k] + cell[k+1:])
                a, b, step = (i, j, 1) if adjoint else (j, i, -1)
                out[b] += (-1)**k*(np.roll(data[a], step, axis) - data[a])
        return out

    links = [(i,) for i in axes]
    u = incidence_map(potential, links, pairs, True)
    v = incidence_map(potential, pairs, triples)
    remainder = test - incidence_map(u, links, pairs) - incidence_map(v, pairs, triples, True)
    assert np.linalg.norm(incidence_map(u, [()], links, True)) < 1e-12
    assert np.linalg.norm(remainder) > 1e-3
    remainder[0] -= 1/n**4
    assert np.linalg.norm(remainder) < 1e-12
    print("EP periodic identity residual", np.linalg.norm(remainder))
    memory()


def response():
    # Project away the off-plane curls and measure the response back on the disk.
    # The outer boundary has tangential value zero on this finite test.
    lens = (4, 4, 4, 4)
    edge, face, cube = ({c: k for k, c in enumerate(cells(lens, d))} for d in (1, 2, 3))
    disk = lambda c: c[0][3] == 2 and 3 not in c[1]
    free = {e: i for i, e in enumerate(e for e in edge if not on_wall(e, lens))}
    curl = np.zeros((len(face), len(free)))
    for f, i in face.items():
        for e, sign in boundary(*f):
            if e in free:
                curl[i, free[e]] = sign
    off = [k for e, k in free.items() if not disk(e)]
    hole = [k for (x, (a,)), k in free.items() if a < 3 and x[3] == 2 and
            all(1 <= t <= 2 for t in x[:3]) and x[a] == 1]
    assert len(hole) == 12
    basis = curl[:, hole]
    support = curl[:, off]
    y = basis - support @ np.linalg.lstsq(support, basis, rcond=None)[0]
    gram = y.T @ y
    assert np.linalg.norm(gram - basis.T @ y) < 1e-10
    assert np.linalg.norm(support.T @ y) < 1e-10
    assert np.linalg.eigvalsh(gram).min() > 1e-2
    row = [k for f, k in face.items() if disk(f)]
    assert np.array_equal(basis[row], y[row])
    # Put a nonzero tangential field on the disk. Remove it before reflection.
    w = y[:, 0]
    odd = w.copy()
    odd[row] = 0
    for (x, axes), k in face.items():
        if x[3] < 2:
            other = x[:3] + (4-x[3]-int(3 in axes),)
            odd[k] = (1 if 3 in axes else -1)*w[face[(other, axes)]]
    assert np.linalg.norm(curl.T @ odd) < 1e-10
    raw, predicted = [], []
    for c in cube:
        x, axes = c
        if x[3] < 2:
            continue
        bd = list(boundary(*c))
        raw.append(sum(s*odd[face[f]] for f, s in bd))
        predicted.append(-sum(s*w[face[f]] for f, s in bd if disk(f)) if 3 in axes else 0)
    assert np.linalg.norm(raw) > 1
    assert np.linalg.norm(np.subtract(raw, predicted)) < 1e-10
    print("DP min response", np.linalg.eigvalsh(gram).min(),
          "MS omitted boundary error", np.linalg.norm(raw))
    memory()


def shear():
    # Work with traces, using integer arithmetic even for the shifted powers.
    count = 0
    m = 4
    for h in (64, 80, 128, 160, 256, 320, 512):
        for b in range(24, h//2+1, 8):
            q = m**(b//12)
            k = (2*h) & -(2*h)
            assert q**3 % k == 0 and (h//2) % k
            assert m**(4*h) % (2*k) == 0 and h % (2*k) and (2*h) % (2*k)

            def axial(t):
                return m**(2*h+t) + q**3*8**t

            def shifted(t):
                return m**(2*h+2*t)*q**(2*t//h-1)

            def wide(t):
                return m**(4*h+t) + shifted(t)

            size = m**(2*h)//q
            fixed = axial(2*h)//(m**(2*h)*q**2)
            assert size % k == fixed % k == 0 and 0 < fixed < size
            assert fixed*m**(2*h)*q**2 == axial(2*h)
            assert size*m**(2*h)*q**2 == shifted(h)
            assert size*m**(4*h)*q**4 == shifted(2*h)
            assert shifted(h//2) == m**(3*h) < axial(h)
            # Both earlier shifts kill the first summand but the odd D trace is positive.
            assert (h//2) % (2*k) and (3*h//2) % (2*k)
            assert size*m**(2*h)*q**2 > axial(2*h)
            assert wide(2*h) == axial(4*h)

            a2 = F(m**(4*h), 2) - F(q**5*m**(3*h), 8)
            c = F(q**3*m**(3*h//2), 4)
            assert 0 < a2 < m**(4*h) and 2*q < m**h
            s1 = m**(3*h) + 4*c
            s2 = m**(5*h) + 2*q*a2 + 4*c**2
            s3 = m**(7*h) + 6*q*m**(2*h)*a2 + 4*c**3
            assert s1 == axial(h) and s2 == wide(h)
            assert s1*s3 >= s2*s2 > axial(2*h)**2 * m**(2*h-1)
            r = 2*h//b
            ratio = F(axial(b)*axial((2*r-1)*b), axial(r*b)**2)
            assert 1 < ratio <= (1+F(1, m**(b//4)))**2
            count += 1
    print("SH exact matched cases", count)


def diagonal():
    # An isotropic nearest-neighbor spin control. The two cuts use different bonds.
    def rows(n):
        return np.array(list(product((0, 1), repeat=n)))

    def shifted_trace(power, n, shift):
        idx = np.arange(2**n)
        turn = ((idx << shift) % (2**n)) + (idx >> (n-shift))
        return sum(power[idx, turn])

    def axial(n):
        x = rows(n)
        same = (x[:, None, :] == x[None, :, :]).sum(axis=2)
        along = (x == np.roll(x, 1, axis=1)).sum(axis=1)
        return np.left_shift(1, same + along[:, None]).astype(object)

    x = rows(4)
    y = x[:, None, :]
    crossing = (y == x).sum(axis=2) + (y == np.roll(x, 1, axis=1)).sum(axis=2)
    c = np.left_shift(1, crossing).astype(object)
    d = c @ c.T
    a, b = axial(4), axial(8)
    p = np.trace(np.linalg.matrix_power(a, 4))
    d2, b2 = d @ d, b @ b
    pd = np.trace(d2)
    assert shifted_trace(d2, 4, 2) == p
    z1, z3 = [shifted_trace(b, 8, r) for r in (1, 3)]
    assert z1 == np.trace(d) and z3 == shifted_trace(d, 4, 2)
    assert pd == shifted_trace(b2, 8, 2)
    upper = shifted_trace(b2 @ b2, 8, 4)
    assert upper == np.trace(d2 @ d2)
    assert 0 < (pd-p)**3 <= (z1-z3)**2*upper and z1 > z3
    for k in range(2, 102, 2):
        assert (k+1)**2 - (1+k//2)*2*k == 1
        assert (k+1)*(1-k) + (1+k//2)*2*k == 1+2*k
    print("OD spin comparison", p, pd, z1, z3, upper)
    memory()


def pressures():
    def omega(p, mu):
        return 2*np.arcsinh(np.sqrt(mu**2/4 + np.sum(np.sin(p/2)**2, axis=-1)))

    def momentum(shape):
        return 2*np.pi*np.moveaxis(np.indices(shape), 0, -1)/np.array(shape)

    def direct(shape, mu):
        q = momentum(shape)
        return -np.log(mu**2 + 4*np.sum(np.sin(q/2)**2, axis=-1)).sum()/2

    def axial(shape, mu):
        n = shape[0]
        w = omega(momentum(shape[1:]), mu)
        return (-n*w/2 - np.log(-np.expm1(-n*w))).sum()

    for s in (4, 8, 12):
        for mu in (1/s**2, 1/s):
            h = s//2
            shapes = [(h, s, s, s), (h, 3*s, s, s), (s,)*4]
            g = []
            for method in (direct, axial):
                a, b, c = [method(shape, mu) for shape in shapes]
                g.append(a+b-2*c)
            assert g[0] > 0 and abs(g[0]-g[1]) < 1e-8
            assert abs(direct(shapes[1], mu) - axial(shapes[1], mu)) < 1e-8
            memory()
    print("six Gaussian shape tests, last log G", g)


if __name__ == "__main__":
    fold()
    cuts()
    pairs()
    field_check()
    green()
    response()
    shear()
    diagonal()
    pressures()
    print("peak bytes", memory())
