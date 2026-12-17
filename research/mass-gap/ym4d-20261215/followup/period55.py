"""PE55. Small deterministic comparisons, no data or Wilson inference."""
from itertools import product
from math import cos, exp, expm1, fsum, log, log1p, pi, prod, sqrt


def near(x, y):
    assert abs(x - y) < 1e-11 * max(1., abs(y)), (x, y)


def chain(p, r):
    # Probability p for state 0 and nonconstant eigenvalue r.
    return [[p + (1-p)*r, (1-p)*(1-r)], [p*(1-r), 1-p+p*r]]


def prob(path, p, r):
    k = chain(p, r)
    return (p, 1-p)[path[0]]*prod(k[x][y] for x, y in zip(path, path[1:]))


def kl(p, q):
    return fsum(v*log(v/q[k]) for k, v in p.items() if v > 0)


def compare():
    # The common extension is stationary and has a hidden fixed phase.
    spec = [(0.4, 0.3, 0.5), (0.6, 0.9, 0.85)]
    base = 0.63
    states = range(2)
    def tilted(z):
        return fsum(w*prob(z, p, r) for w, p, r in spec)
    pi = [tilted((i,)) for i in states]
    l = [sqrt(2*x) for x in pi]
    d = fsum(w*prob((i,), p, r)*chain(p, r)[i][j] *
             log(chain(p, r)[i][j]/chain(.5, base)[i][j])
             for w, p, r in spec for i in states for j in states)
    # Conditioning on the hidden phase gives the entropy rate upper by convexity.
    marks = [-1., .2]
    for u in (1, 2, 4):
        t = u + 2
        paths = list(product(states, repeat=t+1))
        prior = {z: prob(z, .5, base) for z in paths}
        law = {z: tilted(z) for z in paths}
        def reweighted(i, j):
            return {z: prior[z]*l[z[i]]*l[z[j]] for z in paths}
        q = reweighted(0, t)
        dv = kl(law, q)
        for i in (0, t):
            near(dv, kl(law, reweighted(i, i)))
        assert dv <= t*d and exp(-t*d) <= sum(q.values())
        first = fsum(law[z]*(marks[z[0]]-marks[z[t]])**2 for z in paths)
        second = fsum(prior[z]*(l[z[0]]*marks[z[0]]-l[z[t]]*marks[z[t]])**2
                      for z in paths)
        assert abs(sqrt(first)-sqrt(second)) <= 2*sqrt(dv)
        # One step of record on each side, signs observed at outer ends.
        def obs(x, a):
            return .5 + .25*(2*a-1)*(2*x-1)
        def pair(measure):
            return {(a,b): fsum(measure[z]*obs(z[0],a)*obs(z[t],b)
                                for z in paths) for a,b in product(states, repeat=2)}
        p, joint = pair(law), pair(q)
        r1, ru = chain(.5,base), chain(.5,base**u)
        f = [[sum(r1[i][k]*obs(k,a)*l[k] for k in states)
              for i in states] for a in states]
        col = [sum(f[a][i] for a in states) for i in states]
        r2 = sum(x*x/2 for x in col)
        ref = [sum(f[a][i]*col[i]/2 for i in states)/r2 for a in states]
        for a, b in joint:
            near(joint[a,b], fsum(f[a][i]*ru[i][j]*f[b][j]/2
                                 for i,j in product(states, repeat=2)))
        c = fsum(v*v/(ref[a]*ref[b]) for (a,b),v in joint.items())
        ma = [sum(p[a,b] for b in states) for a in states]
        info = kl(p, {(a,b): ma[a]*ma[b] for a,b in p})
        assert sum(q.values())**2 <= c <= r2*r2*(1+base**(2*u))
        assert info <= 2*dv + log(c)
        z = sum(joint.values())
        wrong = z*sum(v/(ref[a]*ref[b]) for (a,b),v in joint.items())
        assert wrong > 2*c   # using the very same path twice
        # Explicitly sum scores from independent normalized replicas.
        near(c, fsum(v*w/(ref[a]*ref[b]) for (a,b),v in joint.items()
                     for key,w in joint.items() if key == (a,b)))
        print(f"u={u} D={dv:.8f} C={c:.8f} information={info:.8f} reused={wrong:.8f}")


def translated():
    # Point-mass original row saturates the Hellinger inequality on a cyclic orbit.
    s, h = 160, 10
    b = [cos(pi*j/(2*h))/sqrt(h) if j<h else 0. for j in range(s)]
    for j in range(1, h):
        b[-j] = b[j]
    near(fsum(x*x for x in b), 1.)
    target = 2-2*cos(pi/(2*h))
    for raw in ([1.]+[0.]*(s-1), [1/s]*s, [.55, .2, .25]+[0.]*(s-3)):
        root = [sqrt(fsum(b[z]**2*raw[j-z] for z in range(s))) for j in range(s)]
        for step in range(1, h+1):
            loss = fsum((root[j]-root[j-step])**2 for j in range(s))
            assert loss <= step**2*target + 1e-14
            if raw[0] == 1. and step == 1:
                near(loss, target)
    # A uniform box of comparable width has larger one-step translation error.
    assert 2/(2*h-1) > (pi/(2*h))**2
    print(f"shift Hellinger norm={sqrt(target):.8f} uniform={sqrt(2/(2*h-1)):.8f}")


def signals():
    # Each momentum in the small three-dimensional box has |p| <= 1/T.
    # Counting just these modes suffices for a massless gas lower test.
    for s in (10**6, 10**12):
        t = 4*log(s)
        n = int((s/t)**3)
        m = int(s/(12*t))**3
        heavy = n*log1p(exp(-t)/16)
        light = m*log1p(exp(-1)/16)
        static = log1p(1/16)
        assert heavy < 1e-5 < static < 1 < light
        print(f"S={s} heavy={heavy:.6g} soft={light:.6g} static={static:.6g}")
    # Small fixed versus vanishing light amplitude, after very late waits.
    a = 1e-18
    g = lambda t: (1-a)*exp(-t)+a*exp(-t/20)
    near(g(1)/g(0), exp(-1))
    near(g(100)/g(99), exp(-.05))
    for x in (10, 100, 1000):
        # x = sqrt(log S). A collapsing mode vanishes on the growing delay.
        assert exp(-1/x) > .9 and -expm1(-x) > .999
    print(f"early={g(1)/g(0):.8f} late={g(100)/g(99):.8f}")


if __name__ == "__main__":
    compare()
    translated()
    signals()
