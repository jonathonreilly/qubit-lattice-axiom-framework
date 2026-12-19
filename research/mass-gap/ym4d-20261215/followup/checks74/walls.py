"""WS74 combinatorics and WT74 controls. No lattice simulation."""
from itertools import combinations, product
from math import ceil, cos, exp, fsum, log, log2, sin

import os
import resource
import sys


def check_limits():
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
        assert os.environ[key] == "1"
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
    return rss


check_limits()


def walls():
    # Small uneven periodic tiling. Build positively oriented plaquettes
    # directly. Check every crossing, including the two-axis corners.
    def step(x, i):
        return x[:i] + ((x[i]+1) % 7,) + x[i+1:]

    count = [0]*4
    for x in product(range(7), repeat=4):
        for i, j in combinations(range(4), 2):
            bases = (x, step(x, i), step(x, j), x)
            blocks = {tuple(c >= 3 for c in base) for base in bases}
            count[len(blocks)] += 1
            if len(blocks) > 1:
                assert all(any(c in (0, 2, 3, 6) for c in base) for base in bases)
    assert sum(count) == 6*7**4 and count[3] > 0
    print("faces touching 1, 2 and 3 blocks", *count[1:])
    assert (4/8192 + 24/512**2)*40**2 < 1
    assert 80*8*1536*6/512**2 < 32
    for k in range(1024, 10000):
        b = ceil(12*log2(k))+60
        assert b <= k//4
        assert 9**8 * 4096*k**12 <= 2**b
    # Exact integer check of both path counts after multiplying by 2^b.
    assert 4*3**4*6*2*8 < 4096*20
    print("row sum, mask, path and blocked constants checked")


def mul(q, r):
    a,b,c,d = q
    e,f,g,h = r
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def half(face):
    def inv(q):
        return (q[0], -q[1], -q[2], -q[3])
    a,b,c,d = face
    return mul(mul(a,b), mul(inv(c),inv(d)))[0]


def spin(t, axis):
    return (cos(t),) + tuple(sin(t) if i == axis else 0.0 for i in range(3))


def quaternion():
    a = 0.001
    references = [spin(0.6+i/7, i%3) for i in range(4)]
    h = half(references)
    peak = 0
    for signs in product((-1, 0, 1), repeat=4):
        obs = [mul(spin(a*u, (i+1)%3), q)
               for i, (u, q) in enumerate(zip(signs, references))]
        linear = h + fsum(half(references[:j] + [obs[j]] + references[j+1:])-h
                          for j in range(4))
        peak = max(peak, abs(half(obs)-linear)/a**2)
    assert 0.01 < peak < 6
    print(f"noncommuting face, maximum remainder per squared displacement {peak:.6f}")


def pressure():
    # Each block has a visible label y and a hidden sign x. Use deliberately
    # larger residual couplings for a measurable truncation test.
    signs = (-1, 1)
    n = 8
    radius = 1
    strength = 0.018
    q = 2*strength
    states = list(product(signs, repeat=n))

    def field(y, i):
        return 0.77*y[i%n] - 0.24*y[(i-1)%n] + 0.35

    def local(y, j, t, width):
        if width is None:
            logw = [(sum(x[i]*field(y, i) + t*strength*x[i]*x[i-1]
                         for i in range(n)), strength*x[j-1]*x[j]) for x in states]
        else:
            # Cut an interval around edge j-1,j. The two fixed exterior signs
            # enter the conditional weight, and label data remain unchanged.
            logw = []
            for a in product(signs, repeat=2+2*width):
                x = (1,) + a + (1,)
                value = sum(u*field(y, j-1-width+i) for i, u in enumerate(a))
                value += t*strength*sum(u*v for u,v in zip(x, x[1:]))
                logw.append((value, strength*x[1+width]*x[2+width]))
        z = fsum(exp(v) for v,_ in logw)
        return log(z), fsum(exp(v)*g for v,g in logw)/z

    def integrated(y, width):
        # Use joint edge expectations on the circle when width is None.
        def slope(t):
            if width is not None:
                return fsum(local(y,j,t,width)[1] for j in range(n))
            pairs = [(sum(x[i]*field(y, i) for i in range(n)),
                      strength*sum(x[i]*x[i-1] for i in range(n))) for x in states]
            return fsum(g*exp(v+t*g) for v,g in pairs)/fsum(exp(v+t*g) for v,g in pairs)

        m = 12
        return fsum((1 if j in (0,m) else 2 if j%2 == 0 else 4)*slope(j/m)
                    for j in range(m+1))/(3*m)

    worst, err = 0.0, 0.0
    z, approx = [], []
    for y in states:
        val = local(y, 0, 1, None)[0]
        base = fsum(log(exp(field(y,i))+exp(-field(y,i))) for i in range(n))
        est = base + integrated(y, radius)
        worst = max(worst, abs(est-val))
        c = 1.1*sum(y[i]*y[i-1] for i in range(n))
        z.append(exp(val+c))
        approx.append(exp(est+c))
        if y[0:4] == (-1,1,-1,1):
            err = max(err, abs(val-base-integrated(y, None)))
    shift = abs(log(fsum(z)/fsum(approx)))
    assert err < 1e-11
    assert 0 < shift <= worst < n*4*strength*q**(radius+1)
    print(f"{len(states)} record weights, full integration error {err:.3e}")
    print(f"truncated maximum log error {worst:.3e}, partition error {shift:.3e}")


if __name__ == "__main__":
    walls()
    quaternion()
    pressure()
    print("peak RSS", check_limits(), file=sys.stderr)
