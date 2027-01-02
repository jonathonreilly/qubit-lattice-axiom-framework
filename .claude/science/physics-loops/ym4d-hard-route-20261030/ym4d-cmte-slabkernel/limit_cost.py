"""Wide slab truncation constant from scalar radial quadrature (numerical guide)."""
import argparse
import json
import os

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from numpy.polynomial.legendre import leggauss


def time_coefficients(time_modes):
    j = np.arange(1, time_modes+1)
    tj = np.pi*j
    def coefficient(k):
        return np.divide(np.cos(np.pi*k)-1, (np.pi*k)**2,
                         out=np.full(k.shape, 0.5, dtype=float), where=(k != 0))
    x = coefficient(j[:, None]-j) - coefficient(j[:, None]+j)
    z = 2*np.sqrt(2)*(1-(-1)**j)/tj**3
    return tj,x,z


def radial_terms(p, multiplier, coefficients):
    tj,x,z = coefficients
    sj2 = p*p+tj*tj
    r = np.sinc(multiplier*np.sqrt(sj2)/(4*np.pi))**2
    r0 = np.sinc(multiplier*p/(4*np.pi))**2
    mean_sq = (x*((r[:,None]+r)/2))**2
    tt = np.sum(mean_sq/(sj2[:,None]*sj2))
    lt = np.sum(mean_sq/(tj[:,None]**2*sj2))
    wt = np.sum((z*(r0+r)/2)**2/sj2)
    return np.array([8*tt,4*lt,4*wt])/3


def estimate(multiplier, time_modes, cutoff, nodes=12):
    if min(multiplier, time_modes, cutoff, nodes) <= 0:
        raise ValueError("all parameters must be positive")
    coefficients = time_coefficients(time_modes)
    points, weights = leggauss(nodes)
    panels = max(1, int(np.ceil(cutoff * multiplier / (2*np.pi))))
    width = cutoff/panels
    accum = np.zeros(3)
    for index in range(panels):
        for p, weight in zip((index+(1+points)/2)*width, weights*width/2):
            accum += weight * p**4 * radial_terms(p,multiplier,coefficients)
    tt,lt,wt = 2*accum/np.pi**2
    end = 8/(9*np.pi*multiplier)
    total = end+tt+lt+wt
    return dict(A=multiplier, time_modes=time_modes, cutoff=cutoff, nodes=nodes,
                TT=float(tt),LT=float(lt),wall_T=float(wt),end=float(end),
                E=float(total),fraction=float(1-total/(11*np.log(2)/(3*np.pi**2))))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("multiplier", type=float)
    cli.add_argument("--time-modes", type=int, default=32)
    cli.add_argument("--cutoff", type=float, default=128)
    args = cli.parse_args()
    print(json.dumps(estimate(args.multiplier,args.time_modes,args.cutoff),sort_keys=True))
