"""Independent sum of a held-out block per start and cell, at the frozen cuts."""
from analyze import CODES, CUTS, DATA, REPLICA, SIZES, SUMMARY, TAG, guard, write
import csv
import gzip
import math
import numpy as np
from scipy.integrate import quad


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def integrals(gap,u,d):
    if gap<=0:
        return 0., 0.
    # Direct integration in dimensionless action units. h tail beyond 60
    # is below 2e-23 times its mass. The g integrand has limit zero at 0.
    v = min(u*gap,60.)
    p = 1.5*d/u**3 * quad(lambda z:z*z*math.exp(-z),0.,v,epsabs=2e-14)[0]
    t = min(u*gap,1.)
    g = quad(lambda z:z/(1-math.log(z))**1.5,0.,t,epsabs=2e-14)[0]/(2*u*u)
    return p, (1.5*d/(16*u))*g


def block(code,n,start,energies):
    m = n+1
    w = n**4/m**4
    rng = np.random.default_rng([TAG,code,n,start,1])
    energies_by_slot = []
    for side in (2*n,n,2*m,m):
        width = {6:128,8:64}.get(side,512)
        if REPLICA:
            width *= 8
        for copy in (0,1):
            guard()
            name = f'B{code}_b{side}_s{start}_h1_c{copy}.csv.gz'
            with gzip.open(DATA/name,'rt') as f:
                reader = csv.DictReader(f)
                raw = np.array([float(next(reader)['action']) for j in range(width)])
            energies_by_slot.append(raw[rng.integers(width,size=32768)])
    A = np.array(energies_by_slot)
    S = A.sum(axis=0)
    # Different summation order and direct middle-band masks.
    Q = ((A[0]-A[1])**2 + w*(A[6]-A[7])**2
         - ((A[2]-A[3])**2 + w*(A[4]-A[5])**2))/2
    u = code/10
    d = 11*math.log(2)/(3*math.pi**2)
    values = []
    for e in energies:
        guard()
        gap = e-S
        # Bulk quadrature factors are constant at saturation. Only evaluate
        # the unsaturated narrow strips individually.
        p_inf, b_inf = integrals(100/u,u,d)
        p = np.where(gap>0,p_inf,0.)
        b = np.where(gap>0,b_inf,0.)
        for i in np.flatnonzero((gap>0)&(u*gap<60)):
            p[i], b[i] = integrals(gap[i],u,d)
        values.append((float(Q[S<=e].sum()/S.size),p.mean(),b.mean()))
    values.append((float(Q[(S>energies[0])&(S<=energies[2])].sum()/S.size),
                   values[2][1]-values[0][1],values[2][2]+values[0][2]))
    return values


report = []
all_cuts = rows(SUMMARY/'cuts.csv')
for code in CODES:
    for n in SIZES:
        cuts = [float(r['E']) for r in all_cuts if (int(r['code']),int(r['n']))==(code,n)]
        old = rows(SUMMARY/f'blocks_{code}_{n}.csv')
        for start in (0,1):
            for key, fresh in zip((*CUTS,'band'),block(code,n,start,cuts)):
                saved = next(r for r in old if r['cut']==key and int(r['start'])==start and int(r['block'])==0)
                diffs = [abs(v-float(saved[k])) for k,v in zip(('X','P','B'),fresh)]
                report.append(dict(code=code,n=n,start=start,cut=key,dX=diffs[0],dP=diffs[1],dB=diffs[2]))
                if max(diffs)>1e-9:
                    raise RuntimeError(report[-1])
write('replay.csv',report)
