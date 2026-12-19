"""RF84 and NW84. Sphere controls with exact polynomial heat multipliers."""
from itertools import product
from math import cos, exp, fsum, log, pi, sin
from os import PRIO_PROCESS, environ, getpriority
from resource import RUSAGE_SELF, getrusage
from sys import platform

SIGNS = (-1, 1)
PAIRS = tuple(product(SIGNS, repeat=2))
A = 0.7
C = A/2
BETA = 1.7


def nodes(n):
    for j in range(1, n+1):
        angle = pi*j/(n+1)
        yield cos(angle), 2*sin(angle)**2/(n+1)


def multipliers(t):
    return exp(-3*t/BETA), exp(-8*t/BETA)


def moments(v, t):
    l1, l2 = multipliers(t)
    return l1*v, 0.25+l2*(v*v-0.25)


def prior(i):
    return (1+i/2)/2


def refresh(n, t):
    """Integrate all four joint laws, then compute the conditional square separately."""
    z = 1+C*C/4
    l1, l2 = multipliers(t)
    kl = info = loss = relative = direct = square = normalizer = 0.0
    values = {k: 0.0 for k in ((0, 0), (1, 0), (0, 1), (1, 1))}
    for v, w in nodes(n):
        x, y = moments(v, t)
        norm = 1-v*v
        q = {(i, j): prior(i)*prior(j)*(1+(i+j)*A*x+i*j*A*A*y)/z
             for i, j in PAIRS}
        marginal = sum(q.values())
        normalizer += w*marginal
        side = {i: sum(q[i, j] for j in SIGNS) for i in SIGNS}
        fresh = {i: prior(i)*(1+i*A*v)/(1+C*v) for i in SIGNS}
        score = {i: i*A/(1+i*A*v) for i in SIGNS}
        for i, j in PAIRS:
            raw = prior(i)*prior(j)*(1+i*A*v)*(1+j*A*v)/z
            kl += w*q[i, j]*log(q[i, j]/raw)
            info += w*q[i, j]*log(q[i, j]*marginal/(side[i]*side[j]))
            h = (-3*v*score[i]+norm*score[i]*score[j])/BETA
            values[0, 0] += w*h*q[i, j]
            values[1, 0] += w*h*fresh[i]*side[j]
            values[0, 1] += w*h*side[i]*fresh[j]
            values[1, 1] += w*h*marginal*fresh[i]*fresh[j]
        # Multiply the conditional mean difference by 1+C*u at the original u.
        # This cancels its denominator and leaves a linear polynomial in u.
        m = C/(1+C*v)
        constant = sum(prior(i)*(score[i]-m) for i in SIGNS)
        slope = sum(prior(i)*i*A*(score[i]-m) for i in SIGNS)
        square += w*norm*(constant**2+2*constant*slope*x+slope**2*y)/(z*BETA)
        # In invariant frames the three components of grad u are linear in
        # the imaginary quaternion coordinates. Their squared sum is 1-u^2.
        cross = C*(l1+C*v*l2)*norm*m/z
        direct += w*(C*C*(1-y)/z+marginal*norm*m*m-2*cross)/BETA
        displayed = 2*C*(l1+C*v*l2)/(marginal*z)
        loss += w*norm*(4*C*C/z-displayed**2*marginal)/BETA
        relative += w*norm*(displayed-2*m)**2*marginal/BETA
    alternating = sum((-1)**(i+j)*val for (i, j), val in values.items())
    assert abs(normalizer-1) < 1e-13 and 0 < info < kl
    assert abs(alternating-square) < 1e-13 and square > 0
    assert abs(alternating-values[1, 1]-square) > 1e-5
    assert abs(loss+relative-4*direct) < 1e-13 and min(loss, relative) > 0
    return kl, info, square, direct


def bochner(n, steps):
    """One prescribed sign, one marginal arm, unit sphere and scaled time."""
    def rates(t):
        l1, l2 = multipliers(t)
        f = h = 0.0
        for v, w in nodes(n):
            x, y = moments(v, t)
            rho = 1+(A+C)*x+A*C*y
            w *= rho/(1+A*C/4)
            d = ((A+C)*l1+2*A*C*l2*v)/rho
            dd = 2*A*C*l2/rho-d*d
            f += w*(1-v*v)*d*d/BETA
            h += w*2*((dd*(1-v*v)-v*d)**2+2*(v*d)**2)/BETA**2
        return f, h
    end = 0.125
    grid = [rates(end*i/steps) for i in range(steps+1)]
    def area(j):
        return end/(3*steps)*fsum((1 if i in (0, steps) else 4 if i % 2 else 2)*r[j]
                                    for i, r in enumerate(grid))
    drop = grid[0][0]-grid[-1][0]
    curvature, ricci = area(1), 4*area(0)/BETA
    assert abs(drop-curvature-ricci) < 1e-10
    assert abs(drop-curvature) > 0.01
    return drop, curvature, ricci


if __name__ == "__main__":
    assert getpriority(PRIO_PROCESS, 0) > 0
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        assert environ[key] == "1"
    rows = []
    for n in (40, 64):
        r = refresh(n, 0.05)
        small = refresh(n, 0.025)
        rows.append(r+small+bochner(n, 4*n))
    assert max(abs(u-v) for u, v in zip(*rows)) < 1e-10
    print("RF84 divergence, conditional information, alternating sum, substitution error")
    for i, t in ((0, 0.05), (4, 0.025)):
        print(f"t={t:.3f}", " ".join(f"{v:.10f}" for v in rows[1][i:i+4]))
    print("NW84 Fisher drop, integrated squared Hessian with factor two, Ricci term")
    print(" ".join(f"{v:.10f}" for v in rows[1][-3:]))
    assert getrusage(RUSAGE_SELF).ru_maxrss*(1 if platform == "darwin" else 1024) < 1_500_000_000
    print("Both sphere grids and negative controls passed")
