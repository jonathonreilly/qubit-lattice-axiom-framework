# Guide only (floating point, no proof role): normalized single-period log product of the
# free transverse field, 2 h^3 sum_{k in Z^3 \ 0} -log(1 - exp(-2 pi h |k|)), against pi^2/45,
# and the doubled-period cost (2 - 1/8) times it, against pi^2/24. Pure python, radial shells.
import math
from collections import Counter
def shell_counts(K):
    # number of integer points with |k|^2 = s, for s <= K^2, by direct count (cubic in K)
    c = Counter()
    K2 = K*K
    for x in range(-K, K+1):
        for y in range(-K, K+1):
            xy = x*x+y*y
            if xy > K2: continue
            for z in range(-K, K+1):
                s = xy+z*z
                if s <= K2: c[s] += 1
    return c
for h in (0.2, 0.1, 0.05):
    K = int(math.ceil(14.0/(2*math.pi*h)))+2
    c = shell_counts(K)
    tot = 0.0
    for s, m in c.items():
        if s == 0: continue
        tot += m*(-math.log1p(-math.exp(-2*math.pi*h*math.sqrt(s))))
    S = 2*h**3*tot
    print(f"h={h:5.3f} K={K:3d} S={S:.6f} pi^2/45={math.pi**2/45:.6f} (15/8)S={15*S/8:.6f} pi^2/24={math.pi**2/24:.6f}")
