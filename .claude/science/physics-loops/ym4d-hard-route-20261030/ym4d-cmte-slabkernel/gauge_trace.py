"""Independent per-momentum time resolvents in midpoint background gauge.

The physical spatial zero mode is evaluated in temporal gauge. This checks the
Wilson normalization, wall terms and gauge determinant in the analytic proof.
The EMB control uses its spin Hessian with Dirichlet time ends and periodic
long spatial direction. All results are floating-point guides.
"""
import argparse
import itertools
import json
import os
from collections import Counter
from math import factorial, prod

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np


def time_system(h, midpoint):
    if midpoint:
        mode = np.arange(h)
        times = np.arange(h) + 0.5
        basis = np.sqrt(2 / h) * np.cos(np.pi * np.outer(times, mode) / h)
        basis[:, 0] /= np.sqrt(2)
    else:
        mode = times = np.arange(1, h)
        basis = np.sqrt(2 / h) * np.sin(np.pi * np.outer(times, mode) / h)
    eigen = 4 * np.sin(np.pi * mode / (2 * h))**2
    return eigen, (basis.T @ (times[:, None] * basis))**2, (basis**2).T @ times**2, basis


def folded_grid(n, spatial_dim):
    folded = range(n // 2 + 1)
    for k in folded:
        for other in itertools.combinations_with_replacement(folded, spatial_dim - 1):
            weight = factorial(spatial_dim - 1) // prod(factorial(c) for c in Counter(other).values())
            p = (k,) + other
            weight *= prod(1 if (2 * i) % n == 0 else 2 for i in p)
            yield p, weight


def evaluate(n, h, dim=4):
    if n < 1 or h < 1 or h > 256 or dim not in (4, 5):
        raise ValueError("use positive box size, 1 <= height <= 256, dimension 4 or 5")
    spatial = dim - 1
    ld, xd, x2d, sd = time_system(h, False)
    ln, xn, x2n, sn = time_system(h, True)
    mixing = (sd.T @ (sn[:-1] + sn[1:]))**2
    grid = iter(folded_grid(n, spatial))
    # The p=0 calculation includes transverse charged D fields and the charged
    # temporal plaquette's tridiagonal determinant sin(theta)/sin(theta/h).
    moment = np.sum((np.arange(1,h) / h)**2 * np.arange(1,h) * (h-np.arange(1,h)) / h)
    zero_angle_trace = 16 * (spatial - 1) * moment - 2 * (1 - 1/h**2) / 3 - (h-1)/h**2
    net = h**2 * zero_angle_trace
    abelian = -(h - 1.0)
    count = 0
    for batch in iter(lambda: list(itertools.islice(grid, 768)), []):
        count += sum(weight for _, weight in batch)
        batch = [(p,w) for p,w in batch if any(p)]
        if not batch:
            continue
        p = 2*np.pi/n * np.array([p for p,_ in batch])
        weight = np.array([w for _,w in batch])
        hat = 4*np.sin(p/2)**2
        u = np.sum(hat,axis=1)
        gd, gn = 1/(u[:,None]+ld), 1/(u[:,None]+ln)
        scalar_direct = (dim-3)*(gd @ x2d) + gn @ x2n
        scalar_pair = (dim-3)*np.sum((gd @ xd)*gd,axis=1) + np.sum((gn @ xn)*gn,axis=1)
        spin = np.sum((gd @ mixing) * gn, axis=1)
        k = p[:,0]
        # Traces below are E derivatives, E=theta/h. q^2=4.
        charged = (8*np.cos(k)*scalar_direct - 16*np.sin(k)**2*scalar_pair
                   - 2*(np.sum(gd,axis=1)+np.sum(gn,axis=1))
                   - 8*np.cos(k/2)**2*spin)
        neutral = -(gd @ ld + hat[:,0]*np.sum(gn,axis=1))
        net += weight @ (2*charged+neutral)
        abelian += weight @ neutral
    if count != n**spatial:
        raise RuntimeError("incomplete momentum grid")
    norm = 2*h*n**spatial
    return dict(n=n,h=h,dimension=dim,F=float(net/norm),U1=float(abelian/norm))


def sheet(n,h):
    ld = 4*np.sin(np.pi*np.arange(1,h)/(2*h))**2
    us = 4*np.sin(np.pi*np.arange(n)/n)**2
    return float(-np.sum((2 + 0.5*ld[None,:])/(ld[None,:]+us[:,None]))/(n*h))


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("n",type=int)
    cli.add_argument("h",type=int)
    cli.add_argument("--dimension",type=int,choices=(4,5),default=4)
    args=cli.parse_args()
    print(json.dumps(evaluate(args.n,args.h,args.dimension),sort_keys=True))
