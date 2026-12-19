"""SL91 checks. Heat integrals, plaquette graph distances and a small hidden chain."""

from collections import defaultdict, deque
from itertools import product
from math import cos, exp, fsum, log, pi, prod, sin, sqrt

from controls import check_memory, close, info, marginal, normalize


def heat_trace(t, coefficient, steps):
    # Radial measure up to normalization from the sine series by Poisson
    # summation. Restrict to 16 sqrt(t) and images -1,0,1 for these checks.
    # The tilt is collinear with the observation, with either sign.
    count, first = [], []
    radius = min(pi, 16*sqrt(t))
    for i in range(steps):
        theta = radius*(i+.5)/steps
        image_sum = 0.
        for k in (-1, 0, 1):
            angle = theta+2*pi*k
            image_sum += angle*exp(-angle**2/(4*t))
        weight = image_sum*sin(theta)*exp(coefficient*(cos(theta)-1))
        count.append(weight)
        first.append(weight*cos(theta))
    return 1 - (fsum(first)/fsum(count))**2


def tilt():
    samples = []
    for beta in (.1, 1., 5., 20.):
        t = 1/(1800*beta)
        close(heat_trace(t, 0., 1024), 1-exp(-6*t), 3e-14)
        for sign in (-1, 1):
            a, b = (heat_trace(t, sign*6*beta, n) for n in (512, 1024))
            close(a, b, 3e-14)
            assert 0 < a <= 48*t
            samples.append(a/t)
    print(f"tilt V/t min={min(samples):.6f} max={max(samples):.6f} bound=48")


def geometry(w, side=8):
    # Link index (base vertex, direction). Time has index 3.
    def step(x, axis):
        return tuple(((v + (i == axis)) % side if i < 3 else v + (i == axis))
                     for i, v in enumerate(x))

    graph = defaultdict(set)
    bottom = ((0, 0, 0, 0), 0)
    first = None
    for xyz in product(range(side), repeat=3):
        for t in range(w+1):
            x = xyz+(t,)
            for i in range(3):
                for j in range(i+1, 4):
                    if j != 3 and t == 0:
                        continue
                    face = {(x, i), (step(x, i), j), (step(x, j), i), (x, j)}
                    if bottom in face:
                        first = face - {bottom}
                    for edge in face:
                        graph[edge].update(face-{edge})
    assert first and len(first) == 3
    assert max(map(len, graph.values())) == 18

    def end(e):
        return e[1] < 3 and e[0][3] in (0, w+1)

    terminal = {e for e in graph if end(e) and e[0][3] == w+1}
    distance = dict.fromkeys(terminal, 0)
    queue = deque(terminal)
    while queue:
        x = queue.popleft()
        for neighbor in graph[x]:
            if not end(neighbor) and neighbor not in distance:
                distance[neighbor] = distance[x]+1
                queue.append(neighbor)
    assert len(distance) == (3 + 3*w + w+1)*side**3
    hops = min(distance[e] for e in first)
    assert hops == w
    # Find the shortest length with the spatial link of the first face excluded.
    times_only = {e for e in first if e[1] == 3}
    extra = min(distance[e] for e in times_only)
    assert extra == w+1
    print(f"w={w} degree=18 shortest={hops} time-link start={extra}")


def chain():
    # Enumerate both endpoints, the hidden spins and the outputs. Compare with
    # the conditional product bound and repeat with a mismatched observation.
    for w in (1, 2, 3, 4):
        n = w+2
        raw = {x: .5 * prod((1+.65*a*b)/2 for a, b in zip(x, x[1:]))
               for x in product((-1, 1), repeat=n)}
        table = {}
        for x, y in product(raw, product((-1, 1), repeat=w)):
            table[x+y] = raw[x]*prod((1+.87*a*b)/2 for a, b in zip(x[1:-1], y))
        displays = tuple(range(n, n+w))
        pair = marginal(table, (0, n-1)+displays)
        mixture = marginal(table, displays)
        conditional = info(table, (0,), (n-1,), displays)
        cost = wrong = 0.
        for y, mass in mixture.items():
            p = normalize({k[:2]: v for k, v in pair.items() if k[2:] == y})
            mixed = abs(log(p[1, 1]*p[-1, -1]/(p[1, -1]*p[-1, 1])))
            a, b = marginal(p, (0,)), marginal(p, (1,))
            alt = tuple(-z for z in y)
            other = normalize({k[:2]: v for k, v in pair.items() if k[2:] == alt})
            c = marginal(other, (1,))
            for (x, z), value in p.items():
                ratio = log(value/(a[x,]*b[z,]))
                assert ratio <= mixed+1e-12
                cost += mass*value*ratio
                wrong += mass*value*log(value/(a[x,]*c[z,]))
        close(cost, conditional)
        assert wrong > conditional+.1
        print(f"sign chain w={w} actual={cost:.9f} mismatched={wrong:.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    tilt()
    for width in (1, 2, 4, 6):
        geometry(width)
        check_memory()
    chain()
    check_memory()
