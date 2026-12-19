"""Finite diagnostics. No Wilson spectrum or continuum bound is certified."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import cos, exp, fsum, hypot, log, pi, sin, sqrt
import os
import resource
import sys


def memory():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != 'darwin':
        rss *= 1024
    assert rss < 1_000_000_000
    return rss


def multiply(x, y):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*y)] for row in x]


def power(x, n):
    out = [[float(i == j) for j in range(len(x))] for i in range(len(x))]
    for _ in range(n):
        out = multiply(out, x)
    return out


def trace(x):
    return fsum(row[i] for i, row in enumerate(x))


def arc(t, g, h, omit):
    # Enumerate all raw paths with erasures. Strips of length two.
    n = 4 + g + h
    top = (t[0][0] + t[1][1] + hypot(t[0][0]-t[1][1], 2*t[0][1]))/2
    r = [[v/top for v in row] for row in t]
    gap = power(r, g)
    G = lambda k: log(trace(power(r, k)))
    p, q = defaultdict(float), defaultdict(float)
    for x in product(range(2), repeat=n):
        u = v = 1.
        for j in range(n):
            u *= r[x[j]][x[(j+1) % n]]
            if j < n-g:
                v = u
        a, d = x[0], x[n-g]
        v *= sqrt(gap[a][a]*gap[d][d])
        for b, c in product(range(2), repeat=2):
            prob = (omit if b else 1-omit)*(omit if c else 1-omit)
            key = (a, -1 if b else x[1], -1 if c else x[3+h], d)
            p[key] += u*prob
            if not any(x[n-g+1:]):  # Count the integrated return only once.
                q[key] += v*prob
    zp, zq = fsum(p.values()), fsum(q.values())
    assert abs(log(zp)-G(n)) < 1e-11 and zp <= zq+1e-11 <= exp(G(g))+2e-11
    for key in p:
        assert p[key] <= q[key]+1e-12
        p[key] /= zp
        q[key] /= zq

    def entropy(*indices):
        mass = defaultdict(float)
        for key, prob in p.items():
            mass[tuple(key[i] for i in indices)] += prob
        return -fsum(x*log(x) for x in mass.values() if x)

    a, b, c, d = range(4)
    joint = entropy(a,b)+entropy(b,c)+entropy(c,d)-entropy(b)-entropy(c)-entropy(a,b,c,d)
    i = entropy(b)+entropy(c)-entropy(b,c)
    raw = entropy(a)+entropy(d)-entropy(a,d)
    s = power(r, 2)
    osc = abs(log(s[0][0]*s[1][1]/s[0][1]**2))
    cost = G(g)-G(n)+2*omit*osc
    kl = fsum(x*log(x/q[key]) for key, x in p.items() if x)
    assert kl <= G(g)-G(n)+1e-10 and joint <= kl+2*omit*osc+1e-10
    assert G(n)-1e-10 <= raw <= i+joint+1e-10 <= i+cost+2e-10
    assert i <= G(g)+G(h)-G(n)+1e-10
    print(f'arc {g=} {h=} {omit=} joint={joint:.9f} KL={kl:.9f} I={i:.9f}')
    return joint, G(g)-G(n), kl


def incidence():
    # Construct actual faces incident to each of four links at the origin.
    def move(x, axis, n=1):
        return tuple(v+n*(i == axis) for i, v in enumerate(x))

    def faces(edge):
        x, i = edge
        for j in range(4):
            if i != j:
                for y in (x, move(x, j, -1)):
                    yield frozenset(((y, i), (y, j), (move(y, i), j), (move(y, j), i)))

    def weight(e):
        x, i = e
        return F(18)**(x[0]+int(i == 0)) * (F(1, 5) if i == 0 else 1)

    def enter(face, e):
        return weight(e) - sum(map(weight, face))/39

    ratios = []
    for i in range(4):
        e = ((0,)*4, i)
        for f in faces(e):
            children = [enter(g, j) for g in faces(e) if g != f for j in g if j != e]
            assert len(children) == 15 and min(children) > 0 and enter(f, e) > 0
            ratios.append(sum(children)/(36*enter(f, e)))
    assert max(ratios) < 1
    print('incidences', len(ratios), 'max child/parent', max(ratios))


def circle(size):
    # Independent angle quadrature for CU92, on a U(1) ring with a field.
    x = [2*pi*i/size for i in range(size)]
    n, d, beta, h = 12, 3, 1.65, .48
    kernel = lambda u, v: exp(beta*cos(u-v)+h*(cos(u)+cos(v))/2)/size
    t = [[kernel(u, v) for v in x] for u in x]
    z = trace(power(t, n))

    def insert(sign):
        return [[kernel(u,v)*(-beta*sin(u-v)-h*sin(u)/2 if sign == 1
                              else beta*sin(u-v)-h*sin(v)/2) for v in x] for u in x]

    def pair(a, b):
        lag = d+int(a == -1)-int(b == -1)
        m = multiply(multiply(insert(a), power(t, lag-1)), insert(b))
        return trace(multiply(m, power(t, n-lag-1)))/z

    forward = pair(1, 1)
    odd = sum(a*b*pair(a,b) for a,b in product((1,-1), repeat=2))
    shifts = [.27*sin(1.5*j+.2) for j in range(n)]
    shifted = power(t, 0)
    for shift in shifts:
        shifted = multiply(shifted, [[kernel(u+shift, v) for v in x] for u in x])
    ratio = trace(shifted)/z
    assert odd < -1e-5 and 0 < ratio < 1
    print(f'angle {size=} odd={odd:.10f} error={abs(4*forward-odd):.3g} ratio={ratio:.10f}')
    assert abs(4*forward-odd) < 1e-10
    return odd, ratio


def mesh():
    # Nine squares, usable outer boundary, all patterns on the 12 inner edges.
    sites = range(9)
    bonds = [(u, v) for u in sites for v in sites
             if v == u+3 or (v == u+1 and u//3 == v//3)]
    f = [float((i+1)**2) for i in sites]
    mean, singleton, corrected = ([0.]*9 for _ in range(3))
    bad = 0
    for stage in range(2):
        for flags in product((0, 1), repeat=len(bonds)):
            p = (1/36)**sum(flags)*(35/36)**(len(flags)-sum(flags))
            group = [{i} for i in sites]
            for flag, (u,v) in zip(flags, bonds):
                if flag:
                    joined = group[u] | group[v]
                    for i in joined:
                        group[i] = joined
            g = [sum(f[j] for j in group[i])/len(group[i]) for i in sites]
            for i in sites:
                if not stage:
                    mean[i] += p*g[i]
                    singleton[i] += p*(len(group[i]) == 1)
                else:
                    if len(group[i]) == 1:
                        g[i] += (f[i]-mean[i])/singleton[i]
                    corrected[i] += p*g[i]
            if not stage:
                continue
            assert all(g[u] == g[v] for flag, (u,v) in zip(flags,bonds) if flag)
            bad += any(abs((f[u]-mean[u])-(f[v]-mean[v])) > 1e-10
                       for flag, (u,v) in zip(flags,bonds) if flag)
            flow = defaultdict(float)
            for i in sites:
                a = 4*(i//3)+i%3
                for u, v in zip((a,a+1,a+5,a+4), (a+1,a+5,a+4,a)):
                    flow[min(u,v),max(u,v)] += g[i]*(1 if u<v else -1)
            div = defaultdict(float)
            for (u,v), current in flow.items():
                div[u] += current
                div[v] -= current
            assert max(map(abs,div.values())) < 1e-10
        memory()
    bias = lambda values: max(abs(u-v) for u,v in zip(values,f))
    assert bias(mean) > .1 and bias(corrected) < 1e-9 and bad > 0
    print(f'mesh masks={2**len(bonds)} bias={bias(mean):.7f} corrected<1e-9 naive failures={bad}')


def tree():
    # Noncommuting plaquettes. Inner edge (1,4) absent. Equal weights cancel it.
    def times(x, y):
        a,b,c,d = x
        e,f,g,h = y
        return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
                a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

    def rev(x):
        return (x[0], -x[1], -x[2], -x[3])

    def turn(v, j):
        return (cos(v),) + tuple(sin(v)*int(i == j%3) for i in range(3))

    def word(edges, path):
        x = (1., 0., 0., 0.)
        for a,b in zip(path, path[1:]):
            x = times(x, edges[a,b] if a < b else rev(edges[b,a]))
        return x

    def read(edges, paths):
        r = [0.]*3
        for a,b in zip([0,1,2,5,4,3], [1,2,5,4,3,0]):
            x = word(edges, paths[a]+paths[b][::-1])
            r = [a+b for a,b in zip(r,x[1:])]
        return hypot(*r)

    paths = [[0], [0,1], [0,1,2], [0,3], [0,3,4], [0,1,2,5]]
    errors = []
    for t in [.04,.02,.01,.005]:
        edges = {e:turn(t*(i+1)/7,i) for i,e in enumerate(
                 [(0,1),(1,2),(0,3),(1,4),(2,5),(3,4),(4,5)])}
        loop = word(edges,[0,1,4,3,0])
        other = word(edges,[0,1,2,5,4,1,0])
        target = hypot(*(a+b for a,b in zip(loop[1:],other[1:])))
        del edges[1,4]
        gauges = [turn(1.1+i/7,i+1) for i in range(6)]
        changed = {(u,v):times(times(gauges[u],x),rev(gauges[v]))
                   for (u,v),x in edges.items()}
        assert abs(read(changed,paths)-read(edges,paths)) < 1e-12
        errors.append(abs(target-read(edges,paths)))
    ratios = [a/b for a,b in zip(errors,errors[1:])]
    assert min(ratios) > 3.5
    print('tree gauge error<1e-12, successive error ratios', *(round(x,4) for x in ratios))


if __name__ == '__main__':
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    for name in ['OPENBLAS', 'OMP', 'MKL', 'NUMEXPR']:
        assert os.environ[name+'_NUM_THREADS'] == '1'
    assert os.environ['VECLIB_MAXIMUM_THREADS'] == '1'
    memory()
    for t in ([[2., .7], [.7, 1.]], [[1., .018], [.018, 1.]]):
        arc(t, 3, 3, 1/36)
        joint, gap, kl = arc(t, 6, 2, .65)
        print('omission comparison', 'joint > return KL', joint > kl, 'joint > pressure drop', joint > gap)
        assert joint > kl
    assert joint > gap  # Slow chain defeats dropping both display errors.
    incidence()
    coarse, fine, check = circle(14), circle(28), circle(32)
    for x, y, z in zip(coarse, fine, check):
        assert abs(x-y) < 1e-8 and abs(y-z) < 1e-12
    mesh()
    tree()
    print('nice', os.getpriority(os.PRIO_PROCESS, 0), 'peak bytes', memory(), file=sys.stderr)
