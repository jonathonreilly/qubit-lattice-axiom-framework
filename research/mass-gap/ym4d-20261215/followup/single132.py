"""SP132 finite controls. Run with python3 -W error single132.py."""
from math import ceil, exp, log, sqrt


def walk(h, a):
    row = [0.] * (2*h)
    row[h] = 1.
    exits = [0., 0.]
    for _ in range(ceil(2*(2+a)*h*h)):
        out = [0.] * (2*h)
        for k in range(2, 2*h-1):
            q = row[k]/(2+a)
            out[k-1] += q
            out[k+1] += q
            out[k] += a*q
        exits[0] += out[1]
        exits[1] += out[-1]
        out[1] = out[-1] = 0.
        row = out
    assert abs(sum(row) + sum(exits) - 1) < 1e-11
    assert min(exits) > .25 and abs(exits[0]-exits[1]) < 1e-11


def conditional(a):
    # Two marks and an opposite reading with a common binary latent spin.
    # The second mark is rare. Enumerate the three-variable law exactly
    # up to roundoff, recomputing the predictors at each prefix.
    law = {}
    for i in (0, 1):
        for j in (0, 1):
            for y in (0, 1):
                law[i, j, y] = 0.
                for h in (0, 1):
                    p = a*(1.75 if h else .25)
                    law[i, j, y] += .5 * (.8 if i == h else .2) * (
                        p if j else 1-p) * (.91 if y == h else .09)
    def mass(k, z, y):
        return sum(v for x, v in law.items()
                   if x[:k] == z and (y is None or x[2] == y))
    info = sum(p*log(p/(mass(2, x[:2], None)*mass(0, (), x[2])))
               for x, p in law.items())
    score = total = 0.
    for k, b in enumerate((.5, a)):
        for z in ([()] if not k else [(0,), (1,)]):
            for y in (0, 1):
                w = mass(k, z, y)
                p = mass(k+1, z+(1,), y)/w
                q = mass(k+1, z+(1,), None)/mass(k, z, None)
                div = p*log(p/q)+(1-p)*log((1-p)/(1-q))
                env = max(p/b, q/b, (1-p)/(1-b), (1-q)/(1-b))
                gain = (p-q)**2/(b*(1-b))
                assert gain <= 4*env*div + 1e-13
                score += w*gain
                total += w*div
    assert abs(total-info) < 1e-12 and score <= 8*total + 1e-12


for width in (2, 4, 11, 23):
    for delay in (0., 1., 9.25):
        walk(width, delay)
for rare in (.25, 1.e-3, 1.e-8):
    conditional(rare)
# L=1 is not generally legitimate. Reveal a rare bit exactly.
p = 1.e-5
assert -4*(p*log(p)+(1-p)*log(1-p)) < 1.
# Compare rates from logs to avoid underflow on the large time scale.
for m in (10, 50, 500):
    beta = 2*log(m)
    t = (1+beta)*m**8 * log(2+m+beta)**5
    ln_n = log(m*t)
    assert 3*ln_n/t < .01
    # A radius with small enough exponential rate can be paid.
    g, E, eta = 1., .75, .05
    assert E-g+3*eta < 0 and E-g+3*.1 > 0
# Check the sign of the extra rate from motion.
delta = .13
edge = -.25*log((1-sqrt(1-4*delta))/2)
assert abs(exp(-4*edge)-exp(-8*edge)-delta) < 1e-14
print("SP132 controls passed")
