"""Finite diagnostics for IV96, JO96, MX96 and OU96. No Monte Carlo."""
from collections import defaultdict
from itertools import product
from math import cos, exp, fsum, log, pi, sin, sinh, sqrt, tanh
import os
import resource
import sys


def guard():
    assert __debug__ and sys.platform == "darwin"
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[key] == "1"
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_500_000_000


def nodes(n):
    for i in range(1, n + 1):
        theta = pi * i / (n + 1)
        yield cos(theta), 2 * sin(theta)**2 / (n + 1)


def ratio_series(r, degree):
    # 2 I_(n+1)(r)/r with leading (r/2)^n/(n+1)! factored out.
    term = total = 1.0
    for j in range(1, 101):
        term *= r*r / (4*j*(j + degree + 1))
        total += term
        if term < 1e-19:
            return total
    raise ArithmeticError("series failed to converge")


def m(r):
    return ratio_series(r, 0)


def spherical_mean(r, s, dot, n):
    # Independent angular integration of exp(r u_1 + s u·v), v_1=dot.
    def summand(z):
        a = s * sqrt((1 - dot**2) * (1 - z*z))
        return exp((r + s*dot)*z) * (sinh(a)/a if a else 1)
    return fsum(w*summand(z) for z, w in nodes(n))


def inverse(n):
    errors, wrong, minima = [], [], []
    length = 150
    for beta, lam in ((0.25, 0.55), (0.75, 1.25), (1.75, 2.5)):
        rho = beta/lam
        # The tail of sum (j+1)^2 rho^j times the largest angular likelihood.
        tail = (length+1)**2*rho**length / (1-rho*((length+2)/(length+1))**2)
        assert tail*exp(lam) < 1e-12
        coeff = [(j+1)*rho**j*ratio_series(beta, j)/ratio_series(lam, j)
                 for j in range(length)]
        values = []
        for t, weight in nodes(n):
            before, current = 0., 1.
            terms = []
            for val in coeff:
                terms.append(val*current)
                before, current = current, 2*t*current-before
            # t is the component of the exit direction along -y.
            density = fsum(terms)
            minima.append(density)
            values.append((t, weight*density))
        for dot in (-1., -0.67, -0.03, 0.28, 0.9, 1.):
            def angular(t):
                r = lam * sqrt((1-dot*dot)*(1-t*t))
                return exp(-lam*t*dot) * (sinh(r)/r if r else 1)
            avg = fsum(weight * angular(t) for t, weight in values)
            errors.append(abs(avg*exp(beta*dot) - 1))
            wrong.append(abs(avg*exp(-beta*dot) - 1))
    assert max(errors) < 1e-8 and max(wrong) > 1e-4 and min(minima) > 0
    print(f"IV n={n} tests={len(errors)} max_error={max(errors):.4g}"
          f" wrong_sign={max(wrong):.6g} min_sample={min(minima):.6g}")


def integrated(n):
    errors, wrong, prediction = [], [], []
    for b in (0.4, 1., 3., 8.):
        for dot in (-1., -0.71, 0., 0.23, 0.97, 1.):
            direct = spherical_mean(b, b/5, dot, n)
            formula = m(sqrt(b*b+(b/5)**2+2*b*b*dot/5))
            errors.append(abs(direct/formula-1))
            wrong.append(abs(m(b)*m(b/5)/formula - 1))
        # Interpolation of two distinct mixtures vs direct KL.
        grid = [(w*exp(b*z)/m(b), w*exp(-b*z)/m(b), z)
                for z, w in nodes(n)]
        pairs = [(0.74*a+0.26*c, 0.39*a+0.61*c) for a, c, _ in grid]
        direct = fsum(p*log(p/q) for p, q in pairs)
        def integrand(t):
            return (1-t)*fsum((p-q)**2/((1-t)*q+t*p) for p, q in pairs)
        quad = fsum((1 if j in (0,n) else 2 if j%2 == 0 else 4)
                    * integrand(j/n) for j in range(n+1))/(3*n)
        errors.append(abs(quad-direct))
        # Perturbing a fair mixture. The sign posterior mean should be tanh.
        for a, c, z in grid:
            errors.append(abs((a-c)/(a+c) - tanh(b*z)))
        # Finite high-precision test of the explicit predictor, normal truncated at 10.
        k = (1+b)**2
        points = [(j*10/n, exp(-0.5*(j*10/n)**2)*10/(n*sqrt(2*pi)))
                  for j in range(-n,n+1)]
        loss = fsum(0.5*(a+c)*fsum(w*(tanh(b*z)-tanh(b*(z+x/sqrt(k))))**2
                                    for x, w in points) for a,c,z in grid)
        var = fsum(0.5*(a+c)*tanh(b*z)**2 for a,c,z in grid)
        assert 0 < loss < var*3
        if b >= 1:
            assert loss < var
        prediction.append(loss/var)
    assert max(errors) < 1e-8 and max(wrong) > 1e-4
    print(f"MX/OU n={n} max_error={max(errors):.4g} wrong_product={max(wrong):.6g}"
          " loss_ratios=" + ",".join(f"{x:.7g}" for x in prediction))
    return prediction


def cmi(table, a, b, given):
    def law(inds):
        out = defaultdict(float)
        for row, weight in table:
            out[tuple(row[j] for j in inds)] += weight
        return out
    def entropy(p):
        return -fsum(w*log(w) for w in p.values())
    g, ag, bg, abg = map(law, (given, a+given, b+given, a+b+given))
    by_entropy = entropy(ag) + entropy(bg) - entropy(g) - entropy(abg)
    def gain(key):
        x, y, z = key[:len(a)], key[len(a):len(a)+len(b)], key[len(a)+len(b):]
        return log((abg[key]/bg[y+z])/(ag[x+z]/g[z]))
    by_prediction = fsum(w*gain(key) for key,w in abg.items())
    return by_prediction, abs(by_entropy-by_prediction)


def ring():
    # Two signs on five rows. Only the two central rows have no intra-row bonds.
    x, y, d, c, z = (0,1), (2,3), (4,5), (8,9), (10,)
    slacks, errors = [], []
    for beta, side, reveal in product((0.21, 0.83, 1.6), (0., 0.7), (0.2, 0.8)):
        raw = []
        for row in product((-1,1), repeat=10):
            energy = beta*sum(row[j]*row[(j+2)%10] for j in range(10))
            energy += side*sum(row[i]*row[i+1] for i in (4,6,8))
            # A single joint output. Use two noisy x signs with mean 0.63*x
            # and independent y reveals, substituting a fair sign for a blank.
            # Mix the product of both x signs and y0 with the other y sign.
            mean = reveal*(0.6*0.63**2*row[0]*row[1]*row[2] + 0.4*row[3])
            for bit in (-1,1):
                raw.append((row+(bit,), exp(energy)*(1+bit*mean)/2))
        mass = fsum(w for row,w in raw)
        table = [(row,w/mass) for row,w in raw]
        def info(a,b,cond):
            val, err = cmi(table,a,b,cond)
            errors.append(err)
            return val
        cost = info(c,y,x) + info(x+c,d,y)
        enlarged = info(x+c,y+d,z)
        base = info(x,y,z)
        errors.append(abs(enlarged-base-info(c,y,x+z)-info(x+c,d,y+z)))
        joint = info(x,y,c+d+z)
        diagonal = info((0,),(2,),c+d+z) + info((1,),(3,),c+d+z+(0,2))
        errors.append(abs(info((0,2),(1,3),c+d)))
        slacks.extend((cost+base-enlarged, enlarged-joint, joint-diagonal))
    # All-off-site conditioning double counts a single parity constraint.
    parity = [(r+(r[0]*r[1]*r[2]*r[3],),1/16)
              for r in product((-1,1),repeat=4)]
    bad = sum(cmi(parity,(i,),(2+i,),(1-i,3-i,4))[0] for i in (0,1))
    excess = bad-cmi(parity,x,y,(4,))[0]
    assert min(slacks) >= -1e-10 and max(errors) < 1e-8 and excess > 1e-4
    print(f"JO rings=12 max_error={max(errors):.4g} min_slack={min(slacks):.6g}"
          f" wrong_conditioning_excess={excess:.8g}")


if __name__ == "__main__":
    guard()
    results = []
    for order in (192, 384):
        inverse(order)
        results.append(integrated(order))
        guard()
    spread = max(abs(x-y) for x,y in zip(*results, strict=True))
    print(f"high_precision_grid_difference={spread:.5g}")
    assert spread < 1e-8
    ring()
    guard()
    print("checks passed")
    print("peak_bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "nice", os.getpriority(os.PRIO_PROCESS, 0), file=sys.stderr)
