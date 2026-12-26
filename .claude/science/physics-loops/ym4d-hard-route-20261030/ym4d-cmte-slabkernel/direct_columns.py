"""Direct position-space inversion for h=1,2 on wider even tori.

Translation invariance gives the normalized trace from site-zero columns.
Reflection subspaces reduce sparse LU memory without spatial Fourier modes.
Run with the work directory set to this folder and PYTHONDONTWRITEBYTECODE=1.
"""
import argparse
import itertools
import json
import os
import sys

sys.dont_write_bytecode = True
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

from direct import apply_q, periodic_shifts, real_hessian
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu


def parity_bases(n):
    basis = np.eye(n)
    even = [basis[:,0], basis[:,n//2]]
    odd = []
    for i in range(1,n//2):
        even.append((basis[:,i]+basis[:,-i])/np.sqrt(2))
        odd.append((basis[:,i]-basis[:,-i])/np.sqrt(2))
    return tuple(sp.csc_matrix(np.column_stack(part)) for part in (even,odd))


class DirectPoisson:
    """Factor the periodic scalar Laplacian on eight reflection sectors."""
    def __init__(self, lap, n, mass):
        self.mass = mass
        self.factors = []
        parity = parity_bases(n)
        for signs in itertools.product(range(2), repeat=3):
            x,y,z = (parity[i] for i in signs)
            frame = sp.kron(x,sp.kron(y,z,format="csc"),format="csc")
            block = (frame.T @ lap @ frame).tocsc()
            block += mass*sp.eye(block.shape[0],format="csc")
            anchored = not mass and not any(signs)
            if anchored:
                block = block[1:,1:].tocsc()
            lu = splu(block,permc_spec="MMD_AT_PLUS_A")
            self.factors.append((frame,lu,anchored))

    def __call__(self, data):
        rhs = data if self.mass else data - np.mean(data,axis=0)
        answer = np.zeros_like(data)
        for frame,lu,anchored in self.factors:
            source = frame.T @ rhs
            if anchored:
                part = np.zeros_like(source)
                part[1:] = lu.solve(source[1:])
            else:
                part = lu.solve(source)
            answer += frame @ part
        if not self.mass:
            answer -= np.mean(answer,axis=0)
        return answer


def compute(n,h,m):
    if n % 2 or not 4 <= n <= 32 or h not in (1,2) or m < 1:
        raise ValueError("use even 4 <= n <= 32, h=1,2 and m>=1 for this memory budget")
    sites = n**3
    shifts = periodic_shifts(n)
    grad = sp.vstack([s-sp.eye(sites,format="csr") for s in shifts],format="csr")
    lap = (grad.T @ grad).tocsr()
    a,b,c = real_hessian(shifts,h)
    precision = a[0::3,0::3].tocsr()
    source_transpose = b[1::3,0::3].tocsr()
    direct_trace = sum((c[i::3,i::3] for i in range(3)),sp.csr_matrix(precision.shape))
    del a,b,c

    wall_solve = DirectPoisson(lap,n,0)
    if h == 2:
        shifted = lap+2*sp.eye(sites,format="csr")
        time_one_solve = DirectPoisson(lap,n,2)

    def inverse(rhs):
        output = np.empty_like(rhs)
        output[-sites:] = h*wall_solve(rhs[-sites:])
        if h == 2:
            internal = rhs[:-sites] + grad @ (grad.T @ rhs[:-sites])/2
            for axis in range(3):
                sl = slice(axis*sites,(axis+1)*sites)
                output[sl] = time_one_solve(internal[sl])
        return output

    def residual(rhs):
        output = np.empty_like(rhs)
        for start in range(0,rhs.shape[0],sites):
            sl = slice(start,start+sites)
            op = lap if start == rhs.shape[0]-sites else shifted
            output[sl] = rhs[sl]-op @ apply_q(op,rhs[sl],m)
        return output

    def residual_score_transpose(rhs):
        return (residual(source_transpose @ rhs)+source_transpose @ residual(rhs))/2

    field_count = 3*(h-1)+1
    probe = np.zeros((field_count*sites,field_count))
    probe[np.arange(field_count)*sites,np.arange(field_count)] = 1
    green_column = inverse(probe)
    projected = probe.copy()
    projected[-sites:] -= np.mean(projected[-sites:],axis=0)
    inverse_error = np.max(np.abs(precision @ green_column-projected))
    # tr(G K G K^T) and tr(G K^T G K) are equal by cyclicity, and each
    # translation-averaged trace can be read at one spatial site.
    gc = np.sum(green_column*(direct_trace @ probe))
    bsq = 2*np.sum((source_transpose @ green_column)*inverse(source_transpose @ probe))
    lsq = 2*np.sum(residual_score_transpose(green_column)*inverse(residual_score_transpose(probe)))
    return dict(n=n,h=h,m=m,F=float(h*(gc-bsq)/2),excess=float(h*lsq/2),
                inverse_projector_max_abs=float(inverse_error),
                real_dimension=3*(field_count*sites-1))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ("n","h","m"):
        cli.add_argument(key,type=int)
    args=cli.parse_args()
    print(json.dumps(compute(args.n,args.h,args.m),sort_keys=True,allow_nan=False))
