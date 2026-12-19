"""Short deterministic checks of RC76, SD76, RT76 and AN76. No stochastic input."""
import math
import os
import resource
import sys

from math import atanh, cos, exp, factorial, fsum, pi, sin, sqrt, tanh


def limits():
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[key] == "1"
    assert os.getpriority(os.PRIO_PROCESS, 0) > 0
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss * (1 if sys.platform == "darwin" else 1024) < 1_000_000_000


def haar(count):
    for j in range(count):
        theta = pi * (j + 0.5) / count
        yield theta, cos(theta), (2 / count) * sin(theta)**2


def harmonics(beta):
    # Independent angular integral of normalized SU(2) characters.
    worst = 0.0
    for n in range(9):
        direct = fsum(w * exp(beta*z) * sin((n+1)*t) / ((n+1)*sin(t))
                      for t, z, w in haar(512))
        series = fsum((beta/2)**(n+2*j) / (factorial(j)*factorial(n+j+1))
                      for j in range(40))
        assert abs(direct - series) < 2e-13
        worst = max(worst, abs(direct - series))
    # w(x) = exp(beta*x_1) - exp(-beta*x_1) solves the ball equation.
    normal = tangent = mass = 0.0
    for _, z, weight in haar(512):
        dw = beta * (exp(beta*z) + exp(-beta*z))
        normal += weight * z*z * dw*dw
        tangent += weight * (1-z*z) * dw*dw
        mass += weight * beta**2 * (exp(beta*z)-exp(-beta*z))**2
    assert normal < tangent + mass
    print(f"beta {beta:g} degrees 0..8 max error {worst:.3g}"
          f" Rellich slack {tangent+mass-normal:.8g}")
    return normal - tangent


# Standard normal quadrature exact through degree nine.
r10 = sqrt(10)
NODES = [(0.0, 8/15)]
for sign in (-1, 1):
    NODES.extend([(sign*sqrt(5-r10), (7+2*r10)/60),
                  (sign*sqrt(5+r10), (7-2*r10)/60)])


def observed(t, scale, m, my, channel):
    # True step sign is conditioned on x,y. The second reading is y itself,
    # E[y|sign] = channel*sign. Average over the observation directly.
    energy = scalar = 0.0
    for sign in (-1, 1):
        for noise, weight in NODES:
            likelihood = scale*t*sign + sqrt(scale*t)*noise
            full = tanh(atanh(my)+likelihood)
            reference = tanh(atanh(m)+likelihood)
            prob = (1+sign*my)*weight/2
            energy += prob * scale * (full-reference)**2
            scalar += prob * scale * (channel*(1-reference**2))**2
    return energy, scalar


def response(beta, bias, field, channel):
    # Two reflected steps are independent signs on a common quaternion axis.
    # Spatial log weight field*x_1. This checks the identities on a smooth
    # starting law, not the density hypothesis for inverse block smoothing.
    h = 0.00002
    total = [0.0] * 10
    norm = 0.0
    for _, z, w in haar(384):
        base = atanh(bias) + beta*z
        m = tanh(base)
        r = 1-z*z
        scale = beta*r
        covariance = scale*(1-m*m)
        for y in (-1, 1):
            my = tanh(base + atanh(channel*y))
            delta = my-m
            prob = w * exp(field*z) * math.cosh(base)**2 * (1+channel*y*m)/2
            norm += prob
            p2 = scale*delta**2
            d = z*delta
            change = scale*(m*m-my*my)
            div = (-3*z+field*r)*delta
            curvature = -z*(field/beta+2*m)-2/beta
            raw = change**2-2*p2*covariance
            signed = (div**2 - 0.5*p2*div + curvature*p2
                      + 2*d*change-3*d*d)
            slope = channel*(1-m*m)
            k2 = scale*slope**2
            e = z*slope
            b = -2*m*scale*slope
            j = (-3*z+field*r)*slope
            scalar_raw = b*b-2*k2*covariance
            scalar_signed = j*j+curvature*k2+2*e*b-3*e*e
            u1, k1 = observed(h, scale, m, my, channel)
            u2, k2h = observed(2*h, scale, m, my, channel)
            values = [raw, signed, (4*u1-u2-3*p2)/(2*h),
                      scalar_raw, scalar_signed, (4*k1-k2h-3*k2)/(2*h),
                      div, y*div, p2*div, 2*d*change-3*d*d]
            for a, value in enumerate(values):
                total[a] += prob*value
    raw, signed, diff, sr, ss, sd, center, cy, wrong_sign, radial = (
        x/norm for x in total)
    assert max(abs(raw-signed), abs(sr-ss), abs(center), abs(cy)) < 2e-12
    assert max(abs(raw-diff), abs(sr-sd)) < 1e-7
    print(f"beta {beta:g} U' {raw:.9g} K' {sr:.9g} "
          f"Bochner error {max(abs(raw-signed),abs(sr-ss)):.3g} "
          f"observation error {max(abs(raw-diff),abs(sr-sd)):.3g}")
    print(f"  errors from reversed cubic {abs(wrong_sign):.8g}"
          f" and omitted normal terms {abs(radial):.8g}")
    assert min(abs(wrong_sign), abs(radial)) > 1e-5


def transfer(d, lag, rho=0.21):
    # One sphere, one nonconstant mode f=2*x_1. The normalized kernel
    # 1+rho*f(x)f(y) is positive for 4*rho < 1. Integrate the pin laws.
    grid = [(2*z, w) for _, z, w in haar(16)]
    mode = rho**d
    trace = 1+mode**4
    j = loss = total = 0.0
    for x, wx in grid:
        for z, wz in grid:
            pair = 1+mode**2*x*z
            q = wx*wz*pair**2/trace
            norm = sqrt((1+mode**2*x*x)*(1+mode**2*z*z))
            loss += q * (-2*math.log(pair/norm))
            for y, wy in grid:
                xy = 1+mode*x*y
                xz = 1+mode*x*z
                w = wx*wy*wz*xy*xz*(1+mode**2*y*z)/trace
                j += w*(4-x*x)*(mode*y/xy-mode*z/xz)**2
                total += w
    assert abs(total-1) < 1e-12
    info = mass = 0.0
    for x, wx in grid:
        for z, wz in grid:
            end = 1+mode**2*x*z
            for v, wv in grid:
                a = 1+rho**lag*x*v
                for y, wy in grid:
                    b = 1+rho**(d-lag)*v*y
                    c = 1+mode*y*z
                    w = wx*wz*wv*wy*end*a*b*c/trace
                    # Ratio to product marginals at the given endpoints.
                    denom = (1+mode*x*y)*(1+rho**(2*d-lag)*v*z)
                    info += w*math.log(b*end/denom)
                    mass += w
    assert abs(mass-1) < 1e-12
    assert 0 < loss <= 2*math.log1p(mode**2)
    ratios = (j/mode**2, loss/mode**2, info/rho**(2*(d-lag)))
    print(f"d {d} prefix {lag} ratios to excited traces "
          + " ".join(f"{v:.8g}" for v in ratios))
    if d >= 6:
        assert max(abs(v-ref) for v, ref in zip(ratios, (6, 2, .5))) < .001


def erasures():
    # Mask bits on three readings: one inner and two outer. Word bit 0 is W.
    # Both a strictly local pair and a nonlocal parity term are present.
    def experiment(cross):
        weights = []
        for word in range(16):
            w, x, y, z = [1-2*((word >> i) & 1) for i in range(4)]
            weights.append(exp(.76*w*x + cross*(.42*w*y*z-.19*x*y+.15*w*z)))
        norm = fsum(weights)

        def entropy(mask):
            table = {}
            for word, value in enumerate(weights):
                key = word & mask
                table[key] = table.get(key, 0.0) + value/norm
            return -fsum(p*math.log(p) for p in table.values())

        cond = {m: entropy(m | 1)-entropy(m) for m in range(0, 16, 2)}
        q, cut = .73, .16

        def mean(v, omit=0):
            ans = 0.0
            for mask in cond:
                if mask & omit:
                    continue
                prob = 1.0
                for bit in (2, 4, 8):
                    if bit != omit:
                        missing = q if bit == 2 else v
                        prob *= 1-missing if mask & bit else missing
                reading = cond[mask]
                if omit:
                    reading -= cond[mask | omit]
                ans += prob*reading
            return ans

        # Only two outer bits, so the omitted-bit polynomials are affine.
        mid = (q+cut)/2
        integral = (q-cut)*(mean(mid, 4)+mean(mid, 8))
        delta = mean(q)-mean(cut)
        assert abs(delta-integral) < 1e-13
        assert mean(q)-cond[14] > .1
        print(f"outer coupling {cross} shell integral {integral:.9g}"
              f" full excess {mean(q)-cond[14]:.9g}")
        return integral

    assert abs(experiment(0)) < 1e-13
    assert experiment(1) > .01


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    limits()
    for beta in (0.5, 1.7, 4.0):
        no_mass = harmonics(beta)
    assert no_mass > 1
    print(f"  overshoot without PDE mass at beta 4 {no_mass:.8g}")
    for case in [(1.3, -0.21, 0.47, 0.72), (2.0, 0.34, -0.68, 0.86)]:
        response(*case)
        limits()
    transfer(3, 1)
    transfer(6, 3)
    erasures()
    limits()
    print("Finite checks passed")
    print("nice", os.getpriority(os.PRIO_PROCESS, 0), "max RSS in OS units",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
