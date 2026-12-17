"""CV56 diagnostics. Rational certificates and direct finite SU(2) maps."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, sin, acos, sqrt
from collections import Counter
from random import Random
import numpy as np

T, a, b, w = Q(1, 8), Q(1, 8), Q(1, 5), Q(1, 16)
r, z, d = 2*a+b, 2*w, Q(1, 20)
rng = Random(20261217)
unit = (1., 0., 0., 0.)
axes = [(0., 1., 0., 0.), (0., 0., 1., 0.), (0., 0., 0., 1.)]


def geometry(n, mu):
    """All actual plaquettes on a period-n torus, with spatial pins at t=0,2."""
    def shift(x, i):
        y = list(x)
        y[i] = (y[i]+1) % n if i < 3 else y[i]+1
        return tuple(y)

    center = ((0, 0, 0, 1), mu)
    faces = []
    staples = []
    for x in product(range(n), range(n), range(n), range(3)):
        for i, j in combinations(range(4), 2):
            if j == 3 and x[3] == 2:
                continue
            face = [((x, i), 1), ((shift(x, i), j), 1),
                    ((shift(x, j), i), -1), ((x, j), -1)]
            faces.append(face)
            for m, (edge, sign) in enumerate(face):
                if edge == center:
                    path = face[m+1:] + face[:m]
                    if sign == 1:
                        path = [(e, -s) for e, s in path[::-1]]
                    staples.append(path)
    return center, staples, faces


def speeds(path, temporal=True):
    return ((w, 0, w) if temporal else (0, 0, 0)) if path[0][0][1] == 3 else (a, b, a)


def incidence(center, paths, faces, temporal=True):
    rates = {center: 1}
    for path in paths:
        for (edge, _), v in zip(path, speeds(path, temporal)):
            if v:
                assert edge not in rates
                assert edge[1] == 3 or edge[0][3] == 1
                rates[edge] = v
    affected, charges = [], Counter()
    for f in faces:
        vs = [rates[e] for e, _ in f if e in rates]
        if vs:
            affected.append(f)
            if 1 not in vs:
                charges[tuple(sorted(vs))] += 1
    cost = sum(m*sum(k)**2 for k, m in charges.items())
    return rates, affected, charges, cost


def gain(cost, temporal=True):
    v = z if temporal else 0
    movement = sum(s*(1-(1+s*s)*T*T/6) for s in [r]*4 + [v]*2)
    return (T*T/2)*(2*(1-d*d)*movement-(1+r*r)/100-4*r*r*d*d-2*(1+v*v)-cost)


for n, mu in product([4, 5, 6], range(3)):
    center, paths, faces = geometry(n, mu)
    rates, affected, charges, cost = incidence(center, paths, faces)
    assert len(paths) == 6 and len(rates) == 17
    assert cost == 5*(8*a*a+4*b*b+4*w*w)+16*a*a+32*a*w
    assert charges[a, a] == 8 and charges[w, a] == 16
    assert gain(cost) > Q(1, 4500)
    assert gain(incidence(center, paths, faces, False)[-1], False) < 0
jac_lo = (1-T*r)**12*(1-T*z)**6
assert 4096/jac_lo < 10000
print('Geometry n=4,5,6 all axes: affected', len(affected),
      'noncentral loss', cost, 'gain', gain(cost))
print('No temporal variation: gain certificate negative. Jacobian lower >', Q(45,100))
assert jac_lo > Q(45,100)


def dot(x, y):
    return sum(c*t for c, t in zip(x, y))


def sub(x, y):
    return tuple(c-t for c, t in zip(x, y))


def scale(t, x):
    return tuple(t*c for c in x)


def normal(x):
    return scale(1/sqrt(dot(x, x)), x)


def randomq():
    return normal(tuple(rng.gauss(0., 1.) for _ in range(4)))


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def mul(x, y):
    s, i, j, k = x
    t, l, m, o = y
    return (s*t-i*l-j*m-k*o, s*l+i*t+j*o-k*m,
            s*m+j*t+k*l-i*o, s*o+k*t+i*m-j*l)


def expq(t, v):
    h = sqrt(dot(v, v))
    return (cos(h*t), *scale(sin(h*t)/h, v[1:])) if h else unit


def orient(x, sign):
    return inv(x) if sign < 0 else x


def walk(U, path):
    out = unit
    for e, sign in path:
        out = mul(out, orient(U[e], sign))
    return out


def action(U):
    return sum(walk(U, face)[0] for face in affected)


def variation(U, J, t, wrong=False):
    out = U.copy()
    h = mul(J, U[center])
    out[center] = mul(expq(t, J), U[center])
    jac = 1.
    for path in paths:
        f = walk(U, path)
        K = mul(h, inv(f))
        K = (0., *K[1:])
        previous = unit
        for (e, sign), v in zip(path, speeds(path)):
            W = orient(U[e], sign)
            if v:
                rot = mul(mul(inv(previous), expq((-1 if wrong else 1)*t*float(v), K)), previous)
                out[e] = orient(mul(rot, W), sign)
            previous = mul(previous, W)
        theta = acos(max(-1., min(1., dot(f, h))))
        s = float(sum(speeds(path)))*t
        phi = theta - s*sin(theta)
        jac *= (1-s*cos(theta))*(sin(phi)/sin(theta))**2
        if not wrong:
            assert abs(dot(walk(out, path), h) - cos(phi)) < 2e-13
    assert all(out[e] == U[e] for e in U if e not in rates)
    return out, jac


def determinant(U, J, t, wrong=False):
    """Differentiate the original 17 link map in 51 Haar-orthonormal coordinates."""
    base, predicted = variation(U, J, t, wrong)
    columns = []
    step = 1.e-5
    for e in rates:
        for Q0 in axes:
            pair = []
            for s in (step, -step):
                test = U.copy()
                test[e] = mul(expq(s, Q0), U[e])
                pair.append(variation(test, J, t, wrong)[0])
            col = []
            for u in rates:
                dq = scale(0.5/step, sub(pair[0][u], pair[1][u]))
                col.extend(mul(dq, inv(base[u]))[1:])
            columns.append(col)
    return abs(np.linalg.det(columns) - predicted)


def sample():
    U = {e: randomq() for face in affected for e, _ in face}
    J = normal((0., *randomq()[1:]))
    h = mul(J, U[center])
    s = randomq()
    v = normal(sub(s, scale(dot(s, h), h)))
    signs = [-1, -1, 1, 1]
    rng.shuffle(signs)
    for path in paths:
        target = U[center] if path[0][0][1] == 3 else scale(signs.pop(), v)
        target = normal(sub(target, scale(rng.uniform(-.015, .015), h)))
        e, sign = path[2]
        U[e] = orient(mul(inv(walk(U, path[:2])), target), sign)
    Aproj = sum(dot(U[center], walk(U, path)) for path in paths if path[0][0][1] != 3)
    assert Aproj < .01 and max(abs(dot(h, walk(U, p))) for p in paths) < 1/64
    return U, J


center, paths, faces = geometry(4, 1)
rates, affected, charges, cost = incidence(center, paths, faces)
deltas, wrongs, errors, wrongerrs = [], [], [], []
for trial in range(12):
    U, J = sample()
    for wrong, ds in [(False, deltas), (True, wrongs)]:
        moved = [variation(U, J, s, wrong) for s in [float(T), -float(T)]]
        ds.append(sum(action(V)-action(U) for V, _ in moved)/2)
        assert all(det >= float(jac_lo) for _, det in moved)
    if trial < 2:
        for t in [float(T), -float(T)]:
            errors.append(determinant(U, J, t))
            wrongerrs.append(determinant(U, J, t, True))
assert min(deltas) >= float(gain(cost))
assert min(wrongs) < 0 and max(wrongerrs) > 1.e-5
assert max(errors) < 2.e-7
print('Pinned SU(2) slab: 12 gains exceed lower bound, four 51D determinants within 2e-7')
print('Deliberately reversed neighbor motion violates gain and polar determinant')


# Original face scores give link fields in each of the four real basis directions.
def field(U, edge):
    local = [face for face in affected if edge in dict(face)]
    assert len(local) == 6
    def coefficient(axis):
        V = U.copy()
        V[edge] = axis
        return sum(walk(V, face)[0] for face in local)
    return tuple(coefficient(axis) for axis in [unit, *axes])


def record(U):
    rows = []
    for path in paths:
        (e1, i), (e2, j), (e3, k) = path
        if e1[1] == 3:
            continue
        in_coords = mul(mul(orient(U[e1], i), orient(field(U, e2), j)), orient(U[e3], k))
        rows.append((walk(U, path), sub(in_coords, U[center])))
    return rows


# A planted failure of the deterministic predictor without the instability event.
U = {e: unit for face in affected for e, _ in face}
for path in paths:
    if path[0][0][1] == 0:
        U[path[1][0]] = scale(-1, unit)
V = U.copy()
V[center] = scale(-1, unit)
for path in paths:
    if path[0][0][1] == 3:
        V[path[1][0]] = scale(-1, unit)
assert record(U) == record(V)
assert dot(U[center], V[center]) == -1
for state in (U, V):
    assert dot(field(state, center), state[center]) == 2
    assert all(field(state, e)[1:] == (0., 0., 0.) for e in rates)
    assert all(dot(axes[0], walk(state, path)) == 0 for path in paths)
    assert sum(dot(f, state[center]) for f, _ in record(state)) == 0
print('Omitting E: identical records and zero force, signed scores 2, chord 2')
c = Q(1, 24*1024**2)
assert 1+5*3+10000*2*c/(Q(1,4500)-2*c)+2*c/(Q(1,50)-2*c) < 20
p, t0 = Q(1,512), Q(2,1024)
assert 4*p*p+t0 < Q(1,20)**2
assert 4*p*p+t0+4*p+2*Q(1,20) < Q(1,2)
assert 4*p+4*p*p < Q(8,1000) < Q(1,64)-t0
print('Rational bounds for the sign split and local moment hold')


def raw(x, y):
    return 4 if x == y else 1


def law(other, ends, epsinv):
    num = {}
    for states in product([0, 1], repeat=len(other)):
        path = (ends[0],) + states + (ends[1],)
        n = 1
        for x, y in zip(path, path[1:]):
            n *= raw(x, y)
        for x, y in zip(states, other):
            n *= epsinv if x == y else 1
        num[states] = n
    return num, sum(num.values())


def check_line(epsinv):
    most_bias = Q(0)
    max_moment = Q(0)
    for size in range(1, 5):
        for other in product([0, 1], repeat=size):
            laws = {ab: law(other, ab, epsinv) for ab in product([0, 1], repeat=2)}
            for A0, B0, C0, D0 in product([0, 1], repeat=4):
                xs, X = laws[A0, B0]
                ys, Y = laws[C0, D0]
                p, q = X*Y, laws[A0, D0][1]*laws[C0, B0][1]
                most_bias = max(most_bias, Q(abs(p-q), p+q)*32**size)
                moment = sum(i*j*8**sum(t != u for t, u in zip(r1, r2))
                             for r1, i in xs.items() for r2, j in ys.items())
                max_moment = max(max_moment, Q(moment, p)/Q(1+Q(14,64))**size)
    return most_bias, max_moment


# beta=log(8), K=[[4,1],[1,4]]. Expose the unprotected line if the copy is removed.
ok = check_line(1024)
bad = check_line(1)
assert max(ok) <= 1 < min(bad)
print('All binary fields length 1-4 and all endpoint orders: both inequalities hold')
print('Independent duplicate fails both the pair moment and the order-bias tests')


def full_bridge(ratio):
    """Direct four-arc sums and conditional prediction on all four row states."""
    e = Q(1, 64*ratio**2)
    alphabet = list(product([0, 1], repeat=2))
    K = np.array([[(ratio if i == k else 1)*(1 if k == l else float(e))
                   for k, l in alphabet] for i, _ in alphabet])
    # K is in stochastic coordinates up to a constant scalar per step.
    for left, right in product(range(4), repeat=2):
        weight = np.array([[K[left,i]*K[i,j]*K[j,k]*K[k,right] for j in range(4)]
                           for i,k in product(range(4), repeat=2)])
        A = weight / np.sqrt(weight.sum(0)[None,:] * weight.sum(1)[:,None])
        sv = np.linalg.svd(A, compute_uv=False)
        assert abs(sv[0]-1) < 1e-12 and abs(sv[2]) < 1e-12
        x = Q(ratio-1, ratio+1)
        assert abs(sv[1]**2-float(2*x*x/(1+x*x)**2)) < 1e-12
    return sv[1]**2


assert full_bridge(4) < full_bridge(1000) < .5
print('All 16 pinned orders for each of two kernels: squared four-arc angle within 1e-12')
