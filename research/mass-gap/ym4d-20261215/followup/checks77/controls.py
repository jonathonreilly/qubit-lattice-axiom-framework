"""Round 77 finite checks. Standard library, no statistical sampling or Wilson simulation."""

import math as m
from collections import defaultdict
from itertools import combinations_with_replacement, product


def check_heights():
    # Four equal time steps and four unit height strips. Count ordered pairs
    # directly (a half square for each diagonal pair), then by horizontal slices.
    size = 4
    curves = list(combinations_with_replacement(range(size + 1), size))
    trials = 0
    for h, k in product(curves, repeat=2):
        # Negatives of the nonincreasing curves.
        if any(a > b for a, b in zip(h, k)):
            continue
        strip = [sum(a <= u < b for a, b in zip(h, k)) for u in range(size)]
        area = sum(b - a for a, b in zip(h, k))
        twice = sum((1 if i == j else 2) * max(0, k[i] - h[j])
                    for i in range(size) for j in range(i, size))
        assert sum(strip) == area
        assert twice == sum(x*x for x in strip)
        assert size * twice >= area*area
        trials += 1
    # The full rectangle makes a missing factor 1/2 fail.
    assert sum((1 if i == j else 2) for i in range(size)
               for j in range(i, size)) == size*size
    print(f"SY77 monotone pairs {trials}, integer slice identity and area bound OK")


def entropy(rows, keys):
    weights = defaultdict(float)
    for row, prob in rows:
        weights[tuple(row[i] for i in keys)] += prob
    return -m.fsum(p*m.log(p) for p in weights.values() if p)


def info(rows, a, b, c=""):
    return (entropy(rows, a+c) + entropy(rows, b+c)
            - entropy(rows, a+b+c) - entropy(rows, c))


def conditional_bit(rows, keys):
    weights, ones = defaultdict(float), defaultdict(float)
    for row, prob in rows:
        key = tuple(row[k] for k in keys)
        weights[key] += prob
        ones[key] += prob*row["w"]
    return {key: ones[key]/prob for key, prob in weights.items() if prob}


def check_masks():
    bits = (0, 1)
    xor = [({"a": a, "y": y, "o": a ^ y}, 0.25) for a, y in product(bits, repeat=2)]
    assert abs(info(xor, "a", "y")) < 1e-14
    assert abs(info(xor, "a", "y", "o") - m.log(2)) < 1e-14
    # X=(w,d) is equivalent to (c,d), c is shared, d has noisy descendants.
    # A=(c,a), Y=(c,y), B redacts both entries or neither. The two priority
    # orders give exactly the integrated one-site conditional entropies.
    for q in (0., .17, .5):
        rows = []
        for c, d, i, j, hole in product(bits, repeat=5):
            prob = .25*(.3 if i else .7)*(.2 if j else .8)*(q if hole else 1-q)
            if prob:
                rows.append((dict(c=c, d=d, w=c ^ d, a=d ^ i, y=d ^ j,
                                  b=None if hole else (c, d ^ j)), prob))
        cost = info(rows, "ca", "wd") - info(rows, "ca", "b")
        total = info(rows, "ca", "w", "b") + info(rows, "ca", "d", "bw")
        assert abs(cost-total) < 1e-14
        gain = tv = 0.
        for mark, side in (("w", ""), ("d", "w"), ("d", ""), ("w", "d")):
            gain += .5*info(rows, mark, "c", side+"b")
            renamed = [(dict(row, z=row["w"], w=row[mark]), prob) for row, prob in rows]
            side = side.replace("w", "z")
            f = conditional_bit(renamed, side+"c")
            g = conditional_bit(renamed, side+"b")
            tv += .5*m.fsum(prob*(f[tuple(row[k] for k in side+"c")]
                                  - g[tuple(row[k] for k in side+"b")])**2
                             for row, prob in renamed)
        transient = info(rows, "wd", "cy")-info(rows, "wd", "c")
        full = info(rows, "wd", "cy")-info(rows, "wd", "b")
        assert -1e-14 <= gain <= cost+1e-14 and tv <= transient+full+1e-14
        if q == 0.:
            assert abs(gain) < 1e-14 and tv > .01
        print(f"LC77 binary q={q:.2f} added-tail={gain:.9f} TV2 sum={tv:.9f} chain={cost:.9f}")


def grid(a, b, n):
    assert n % 2 == 0
    h = (b-a)/n
    for i in range(n+1):
        yield a+i*h, h/3*(1 if i in (0, n) else 4 if i % 2 else 2)


def normal(a, b, n):
    return [(x, w*m.exp(-x*x/2)/m.sqrt(2*m.pi)) for x, w in grid(a, b, n)]


def sigmoid(z):
    r = m.exp(-abs(z))
    return (1 if z >= 0 else r)/(1+r)


GAUSS = normal(-10., 10., 960)


def check_observation():
    # Direct mixture-density integrals. Signal +/-1, noisy, asymmetric label.
    pi = .24
    yp = .8*pi + .1*(1-pi)
    posterior = [(yp, .8*pi/yp), (1-yp, .2*pi/(1-yp))]
    u = sum(w*4*(q-pi)**2 for w, q in posterior)
    var = 4*pi*(1-pi)
    deriv = sum(w*(4*q*(1-q))**2 for w, q in posterior)-var**2

    def evaluate(t):
        pairs = []
        for g, weight in GAUSS:
            f = m.exp(g*m.sqrt(t)-t/2)
            b = m.exp(-g*m.sqrt(t)-t/2)
            ref = pi*f + (1-pi)*b
            for w, q in posterior:
                mix = q*f + (1-q)*b
                delta = 2*(q*f/mix - pi*f/ref)
                pairs.append((weight*w*mix*delta**2, weight*w*mix*m.log(mix/ref)))
        return m.fsum(x for x, _ in pairs), m.fsum(y for _, y in pairs)

    h = 1e-5
    observed = (4*evaluate(h)[0] - evaluate(2*h)[0] - 3*u)/(2*h)
    assert abs(deriv-observed) < 1e-8
    t, lam = .65, .63
    mutual = evaluate(t)[1]
    integrated = m.fsum(w*evaluate(v)[0] for v, w in grid(0, t, 96))
    assert abs(integrated-2*mutual) < 1e-8
    cost = pooled = 0.
    for w, q in posterior:
        p = 2*(q-pi)
        mgf = pi*m.exp(2*lam*t*p*(1-pi))+(1-pi)*m.exp(-2*lam*t*p*pi)
        cost += w*(lam**2*t*p*p/2 + m.log(mgf))
        pooled += w*m.exp(lam**2*t*p*p/2)*mgf
    dual = lam*t*u-cost
    assert 0 < dual < mutual and m.log(pooled)-cost > .001
    assert lam*t*u-lam**2*t*u/2 > mutual
    print(f"OB77 Gaussian derivative error {abs(deriv-observed):.3g}, integral error "
          f"{abs(integrated-2*mutual):.3g}, dual={dual:.9f} information={mutual:.9f}")
    print(f"OB77 pooled log excess {m.log(pooled)-cost:.9f}, omitting signal cost fails")


def check_posterior():
    # Two independent posterior samples share a record. Integrate by sampling
    # the original mixture first, then independently by tilting a centered normal.
    weights = (.72, .24, .04)
    signals = (-.3, .45, 2.7)
    center = m.fsum(a*p for a, p in zip(signals, weights))
    assert abs(center) < 1e-14
    t = .31
    event = 5.
    exact = mass = second = tilt = wrong = 0.
    for g, dw in GAUSS:
        likelihood = [p*m.exp(m.sqrt(t)*g*a - t*a*a/2)
                      for p, a in zip(weights, signals)]
        z = sum(likelihood)
        mass += dw*sum(i*j/z for i in likelihood for j in likelihood)
        wrong += dw*z*z
        tilt += dw*likelihood[-1]**2
        second += dw*likelihood[-1]**2/z
        for a, p in zip(signals, weights):
            obs = t*a + m.sqrt(t)*g
            raw = [r*m.exp(-(obs-t*b)**2/(2*t)) for r, b in zip(weights, signals)]
            exact += dw*p*(raw[-1]/sum(raw))**2
    mgf = sum(p*q*m.exp(t*a*b) for p, a in zip(weights, signals)
              for q, b in zip(weights, signals) if abs(a*b) > event)
    assert abs(mass-1) < 1e-12 and abs(tilt-mgf) < 1e-12
    assert abs(second-exact) < 1e-12 and abs(wrong-1) > .001
    assert exact < 2*m.sqrt(mgf) < 1
    print(f"PT77 posterior pair error {abs(second-exact):.3g}, tail={exact:.9f}, "
          f"bound={2*m.sqrt(mgf):.9f}, missing denominator mass={wrong:.9f}")


def check_caps():
    # Compare direct likelihoods at the midpoint with the shifted-minority formula.
    worst = 0.
    for r, v in product((-6., -1., 0., .4, 5.), (0., .1, 1., 4., 9.)):
        q = sigmoid(r)
        def plug(g):
            fp = m.exp(.5*m.sqrt(v)*g-v/8)
            fm = m.exp(-.5*m.sqrt(v)*g-v/8)
            return fp*fm/(q*fp+(1-q)*fm)
        direct = m.fsum(w*plug(g) for g, w in GAUSS)
        tilted = m.fsum(w*sigmoid(abs(r)-v/2+m.sqrt(v)*g)/sigmoid(abs(r))
                        for g, w in GAUSS)
        worst = max(worst, abs(direct-tilted))
    assert worst < 1e-12
    print(f"CA77 sign channel 25 comparisons, max error {worst:.3g}")
    # Surrogate only. Take r=sqrt(N)*G, L=3N, beta=1, tau=1/2.
    # On the Gaussian grid saturate the sigmoid only beyond 40 log odds.
    target = (3/m.sqrt(2*m.pi), 3*m.sqrt(m.pi/2), m.erfc(.75/m.sqrt(2)))
    errors = []
    for root in (32, 128, 512):
        ew = eh = curve = 0.
        v = 1.5*root
        shifts = [(m.sqrt(v)*g-v/2, w) for g, w in normal(-10., 10., 640)]
        for x, weight in normal(0., 10., 64*root):
            r = root*x
            z = m.exp(-r)
            ew += 2*weight*z/(1+z)**2
            eh += 2*weight*((1+z)**2*(m.log1p(z)/z if z else 1.) + r*(1+z))
            if abs(r-v/2) <= 10*m.sqrt(v)+40:
                val = m.fsum(w*sigmoid(r+s) for s, w in shifts)
            else:
                val = float(r > v/2)
            curve += 2*weight*(1+z)*val
        got = (3*root*ew, 3*root/eh, curve)
        errors.append(tuple(abs(a-b) for a, b in zip(got, target)))
        print(f"CA77 normal surrogate sqrt(N)={root:3} " + " ".join(f"{x:.8f}" for x in got))
    print("CA77 target " + " ".join(f"{x:.8f}" for x in target))
    assert all(a > b > c for a, b, c in zip(*errors))
    assert all(x < y for x, y in zip(errors[-1], (.00001, .011, .003)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_heights()
    check_masks()
    check_observation()
    check_posterior()
    check_caps()
