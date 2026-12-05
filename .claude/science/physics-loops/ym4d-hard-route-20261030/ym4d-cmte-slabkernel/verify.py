"""Replay a finite-group Hessian test and the two finite Gaussian calculations.

Run in this directory. The JSON guides use double precision. No numerical
threshold from this program is required by a proof in the accompanying note.
"""
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from direct import compute, periodic_shifts, real_hessian
from gauge_trace import evaluate as midpoint
from modes import evaluate as modes


def exponential(v):
    norm = np.linalg.norm(v,axis=-1,keepdims=True)
    return np.concatenate([np.cos(norm), np.sinc(norm/np.pi)*v],axis=-1)


def product(a,b):
    scalar = a[...,:1]*b[...,:1] - np.sum(a[...,1:]*b[...,1:],axis=-1,keepdims=True)
    vector = a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]+np.cross(a[...,1:],b[...,1:])
    return np.concatenate([scalar,vector],axis=-1)


def inverse(a):
    return a*np.array([1,-1,-1,-1])


def local_hessian_test(n=4,h=3):
    rng=np.random.default_rng(2212)
    v=rng.normal(size=(h+1,3,n,n,n,3))
    v[[0,-1]]=0
    phi=rng.normal(size=(n,n,n,3))
    phi-=np.mean(phi,axis=(0,1,2))
    gradient=np.stack([phi-np.roll(phi,-1,axis=i) for i in range(3)])
    f=np.arange(h+1)/h
    y=v+(1-f)[:,None,None,None,None,None]*gradient
    angle=np.zeros((h+1,3,1,1,1,3))
    angle[:,0,0,0,0,2]=f
    unit=np.array([1,0,0,0])
    def mass_action(theta,scale):
        links=product(exponential(scale*y),exponential(theta*angle))
        wall=exponential(scale*phi)
        for i in range(3):
            links[0,i]=product(wall,inverse(np.roll(wall,-1,axis=i)))
        times=product(links[1:],inverse(links[:-1]))
        value=np.sum((times-unit)**2)/2
        for i in range(3):
            for j in range(i+1,3):
                ui,uj=links[1:-1,i],links[1:-1,j]
                forward=product(ui,np.roll(uj,-1,axis=i+1))
                back=product(uj,np.roll(ui,-1,axis=j+1))
                value+=np.sum((product(forward,inverse(back))-unit)**2)/2
        return value
    def hessian(theta):
        centre=mass_action(theta,0)
        def diff(step):
            return (mass_action(theta,step)+mass_action(theta,-step)-2*centre)/step**2
        return (4*diff(0.001)-diff(0.002))/3
    step=0.025
    samples=np.array([hessian(step*i) for i in (-2,-1,0,1,2)])
    measured=np.array([samples[2],samples @ np.array([1,-8,0,8,-1])/(12*step),
                       samples @ np.array([-1,16,-30,16,-1])/(12*step**2)])
    tangent=np.r_[v[1:-1].ravel(),phi.ravel()]
    expected=np.array([tangent @ (block @ tangent)
                       for block in real_hessian(periodic_shifts(n),h)])
    error=np.abs(expected-measured)/(1+np.abs(expected))
    if np.max(error)>2e-6:
        raise ArithmeticError(f"Wilson group-product Hessian mismatch: {error}")
    return error


def records(name):
    return [json.loads(line) for line in Path(name+"-results.jsonl").read_text().splitlines()]


def main():
    err=local_hessian_test()
    print("finite group-product relative errors for A, B, C =",*(f"{v:.3g}" for v in err))
    for h in (1,2,4):
        q=modes(4,h,[4],full_grid=True)
        d=compute(4,h,4*h)
        g=midpoint(4,h)
        if max(abs(d["F"]-q["F"]),abs(d["excess"]-q["excess"][str(4*h)]),
               abs(g["F"]-q["F"]))>1e-10:
            raise ArithmeticError("independent Gaussian traces disagree")
        print(f"n=4 h={h} m={4*h} direct F={d['F']:.12g} excess={d['excess']:.12g}")
    for path in ("direct","column"):
        rows=records(path)
        for field in ("mode_F_difference","mode_excess_difference","inverse_projector_max_abs"):
            error=max(abs(row[field]) for row in rows)
            if error>1e-9:
                raise ArithmeticError((path,field,error))
            print(f"{path} {field}: {error:.4g}")
    print("per_element: original quaternion plaquette products were differentiated in a fixed finite field direction.")
    print("per_site: direct real-space differences and time-line products used periodic neighbours on every site.")
    print("per_mode: the full spatial grid was summed with every physical constant component and the wall quotient.")
    print("per_block: the Dirichlet sine inverse was compared with sparse site matrices and a dense quotient solve.")
    print("lattice_wide: two-height curvatures and signed residual costs were compared on finite tori; asymptotic bounds are analytic.")
    print("All reported checks are floating-point diagnostics.")


if __name__ == "__main__":
    main()
