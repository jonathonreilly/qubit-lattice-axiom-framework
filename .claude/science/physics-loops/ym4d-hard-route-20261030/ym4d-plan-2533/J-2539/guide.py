"""Floating-point, synthetic. The comparison tests the separated, calibrated observable only."""
import math, os, resource
print('Niceness', os.getpriority(os.PRIO_PROCESS,0))
assert os.getpriority(os.PRIO_PROCESS,0) >= 1
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS']:
    assert os.environ[key]=='1'
def synthetic(L,a,s,w):
    z, q = 1+s/L, 1+w/L
    U, V, F = (1-a/L)*z*z, q*q, z*q*q
    return math.log(U*(V/F)**2),math.log(U)
def guide():
    h=math.log(2.)
    print('a L max_abs_unit_effect d-d* d(2t)-d(t) uncalibrated_excess')
    for a in (0.,10/33,-10/33):
        for L in (24.,48.,96.,192.):
            xs = [L-i*h for i in range(3)]
            base = [synthetic(x,a,0,0)[0] for x in xs]
            measured, raw = zip(*(synthetic(x,a,0.85,-0.64) for x in xs))
            err=max(abs(m-b) for m,b in zip(measured,base))
            e=measured[0]-measured[1]
            f=measured[1]-measured[2]-e
            r=raw[0]-raw[1]
            print(f'{a:+.6f} {L:.0f} {err:.3g} {e:+.9g} {f:+.9g} {r:+.9g}')
            assert err<1e-13
            if not a:
                assert abs(e)+abs(f)<1e-13 and r< -1.e-6
            else:
                assert a*e>0 and a*f>0
guide()
rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
print('Peak RSS in bytes',rss)
assert rss < 1800000000
