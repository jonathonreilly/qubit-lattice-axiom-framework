"""Three one-plaquette rows. Differentiate entropy in heat time and in space."""
from itertools import product
from math import cos, exp, fsum, log, pi, sin
import os
import resource
import sys


def guard():
    assert sys.flags.optimize == 0 and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[name] == "1"
    scale = 1 if sys.platform == "darwin" else 1024
    assert scale*resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_500_000_000


def quadrature(order):
    # Half trace of a Haar plaquette has the semicircle law on [-1,1].
    angles = [pi*j/(order+1) for j in range(1, order+1)]
    return [(cos(t), 2*sin(t)**2/(order+1)) for t in angles]


def contributions(grid, coeff):
    a, b, c, d = coeff
    for (x, wx), (y, wy), (z, wz) in product(grid, repeat=3):
        weight = wx*wy*wz
        xy, yz, zx, triple = a*x*y, b*y*z, c*z*x, d*x*y*z
        value = 1+xy+yz+zx+triple
        assert value > 0.
        # First route. Differentiate p log p directly in three time variables.
        # Every occurrence of a mark contributes its heat eigenvalue -12.
        u, v, w = xy+zx+triple, xy+yz+triple, yz+zx+triple
        uv, vw, wu = xy+triple, yz+triple, zx+triple
        entropy2 = 144*(uv*(1+log(value))+u*v/value)
        entropy3 = (-12)**3*(triple*(1+log(value))+
                            (uv*w+vw*u+wu*v)/value-u*v*w/value**2)
        # Second route. Compute derivatives of the spatial log density.
        sx = (a*y+c*z+d*y*z)/value
        sy = (a*x+b*z+d*x*z)/value
        sz = (b*y+c*x+d*x*y)/value
        pxy, pyz, pzx = (a+d*z)/value, (b+d*x)/value, (c+d*y)/value
        hxy, hyz, hzx = pxy-sx*sy, pyz-sy*sz, pzx-sz*sx
        third = d/value-pxy*sz-pyz*sx-pzx*sy+2*sx*sy*sz
        # Squared gradient of one loop on all four links is 4(1-x^2).
        gx, gy, gz = 4*(1-x*x), 4*(1-y*y), 4*(1-z*z)
        second = 2*value*gx*gy*hxy*hxy
        cubic = 8*value*gx*gy*gz*hxy*hyz*hzx
        loss = 4*value*gx*gy*gz*third*third
        yield tuple(weight*m for m in (entropy2, second, entropy3, cubic, loss))


def values(order, coeff):
    data = contributions(quadrature(order), coeff)
    return tuple(map(fsum, zip(*data, strict=True)))


def main():
    guard()
    count = 0
    err2 = err3 = drift = 0.
    signed = []
    for a, b, c, d in [(0.15, 0.14, 0.12, 0.), (0.1, -0.1, 0.16, 0.04),
                       (0., 0., 0., 0.19), (0.07, 0.05, 0.13, -0.15)]:
        assert abs(a)+abs(b)+abs(c)+abs(d) < 1.
        for tx, ty, tz in [(0., 0., 0.), (0.01, 0.04, 0.02), (0.07, 0.02, 0.08)]:
            x, y, z = (exp(-12*t) for t in (tx, ty, tz))
            coeff = a*x*y, b*y*z, c*z*x, d*x*y*z
            first, second = (values(k, coeff) for k in (12, 18))
            drift = max(drift, *(abs(u-v) for u, v in zip(first, second, strict=True)))
            entropy2, spatial2, entropy3, cubic, loss = second
            err2 = max(err2, abs(entropy2-spatial2))
            err3 = max(err3, abs(entropy3-cubic+loss))
            signed.append(cubic-loss)
            count += 1
            guard()
    print(f"TR82  three-plaquette densities {count}  quadrature orders 12, 18")
    print(f"order change {drift:.4g}  mixed second error {err2:.4g}  third error {err3:.4g}")
    print(f"signed third range [{min(signed):.8g}, {max(signed):.8g}]")
    assert max(err2, err3, drift) < 2e-10
    assert min(signed) < -0.1 < 0.1 < max(signed)


if __name__ == "__main__":
    main()
