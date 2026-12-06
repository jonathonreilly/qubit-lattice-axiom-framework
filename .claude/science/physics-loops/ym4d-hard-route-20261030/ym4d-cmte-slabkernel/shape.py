"""Fixed-aspect continuum limits of the two-height Wilson sum and trial cost."""
import argparse
import json
import os
import sys

sys.dont_write_bytecode=True
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np
from scipy.integrate import quad
from limit_cost import radial_terms, time_coefficients


def alpha(z):
    return np.exp(-z)/np.expm1(-z)**2


def cubic_shells(cutoff, dim):
    squares=np.arange(cutoff+1)**2
    one=np.zeros(squares[-1]+1)
    one[squares]=2
    one[0]=1
    # In attaching one coordinate only perfect squares have nonzero weight.
    shell=one
    for axis in range(1,dim):
        updated=np.zeros(len(shell)+squares[-1])
        for shift,weight in zip(squares,one[squares]):
            updated[shift:shift+len(shell)]+=weight*shell
        shell=updated
    index=np.flatnonzero(shell)
    return np.sqrt(index),shell[index]


def epstein():
    # Mellin integral split at 1. Poisson summation moves the short-time tail
    # to [1,infinity), where both theta series converge exponentially.
    j2=np.arange(1,8)**2
    def integrand(t):
        delta=2*np.sum(np.exp(-np.pi*t*j2))
        return (t+t**(-1.5))*delta*(3+3*delta+delta**2)
    return np.pi**2*(1.5+quad(integrand,1,np.inf,epsabs=1e-13)[0])


def shape_piece(rho):
    rperp,wperp=cubic_shells(12,2)
    k=np.pi*2*rperp
    sums=wperp[1:] @ alpha(k[1:])/3
    for j in range(1,int(np.ceil(24/rho))+1):
        sums+=2*(wperp @ alpha(np.hypot(np.pi*rho*j,k)))/3
    v,w=cubic_shells(int(np.ceil(6*rho)),3)
    r=2*np.pi*v[1:]/rho
    decay=np.exp(-2*r)
    end=(8/9)*alpha(2*r) - (44/3)*decay/((-np.expm1(-2*r))*r**3)
    return -4/(45*rho**3)-2/(9*rho)+8*sums/rho+(w[1:] @ end)/rho**3


def estimate(rho,ratio=2,multiplier=4,time_modes=48,cutoff=128):
    if min(rho,multiplier,time_modes,cutoff)<=0 or ratio<=1:
        raise ValueError("use positive aspect, multiplier and cutoffs and a ratio above one")
    zeta=epstein()
    gain=(shape_piece(ratio*rho)-shape_piece(rho)
          + (22/3)*(ratio-1)*rho*zeta/(2*np.pi)**4)
    coefficients=time_coefficients(time_modes)
    v,w=cubic_shells(int(np.ceil(cutoff*rho/(2*np.pi))),3)
    total=end_cost=0.0
    for radius,weight in zip(2*np.pi*v[1:]/rho,w[1:]):
        if radius>cutoff:
            break
        r0=np.sinc(multiplier*radius/(4*np.pi))**2
        end_cost+=weight*r0**2/(3*radius**2)
        total+=weight*radius**2*np.sum(radial_terms(radius,multiplier,coefficients))
    end_cost*=4/rho**3
    excess=4*total/rho**3+end_cost
    step=11*np.log(ratio)/(3*np.pi**2)
    return dict(parent_aspect=rho,b=ratio,A=multiplier,J=time_modes,cutoff=cutoff,
                epstein_z3_2=float(zeta),gain=float(gain),excess=float(excess),
                wall_cost=float(end_cost),full_fraction=float(gain/step),
                paid_fraction=float((gain-excess)/step))


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("parent_aspect",type=float)
    cli.add_argument("--ratio",type=int,default=2)
    cli.add_argument("--multiplier",type=float,default=4)
    args=cli.parse_args()
    print(json.dumps(estimate(args.parent_aspect,args.ratio,args.multiplier),sort_keys=True))
