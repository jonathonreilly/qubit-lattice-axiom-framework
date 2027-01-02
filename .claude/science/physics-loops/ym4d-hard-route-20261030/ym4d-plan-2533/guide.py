"""Synthetic normalization and sign guide only. Not evidence for an interaction."""
import math
import resource
import os
priority = os.getpriority(os.PRIO_PROCESS, 0)
print("Inherited niceness", priority)
assert priority >= 10
h = math.log(2.0)
def readings(L, a):
    z, w = 1.0 + 0.6/L, 1.0 - 0.4/L
    U, V, F = z*z*(1-a/L), w*w, z*w*w
    return tuple(map(math.log, (U*(V/F)**2, U, U*(V/(z*F))**2)))
def changes(values):
    x, y, z = values
    return x-y, (y-z)-(x-y)
print("a L excess increase raw_excess mismatch_excess ratios")
for a in [0.0, 0.3, -0.3]:
    for L in [16,32,64,128]:
        (b,c),(raw,_),(bad,_) = (changes(v) for v in zip(*(readings(L-j*h,a) for j in range(3))))
        ratios = (b*L**2/(a*h), c*L**3/(2*a*h*h)) if a else ()
        print(a,L,*(f"{x:.10g}" for x in (b,c,raw,bad,*ratios)))
        if a:
            assert b*a > 0 and c*a > 0
            if L == 128:
                assert all(abs(x-1)<0.08 for x in ratios)
        else:
            assert max(abs(b),abs(c)) <= 1e-12
            assert abs(raw)>1e-12 and bad>1e-12
print("Synthetic criteria met")
rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
print("Peak resident bytes", rss)
assert rss < 1_500_000_000
