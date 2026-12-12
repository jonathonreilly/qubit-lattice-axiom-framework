"""F2 (Gaussian F(s)), F3 (moment scales), F7 (variance at larger s) from momentum blocks. GUIDE only."""
import os, sys, time, math, resource
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import wall

guide = {4: -0.7914546237, 8: -1.2667272316, 16: -1.5792478275, 32: -1.8564974436}
g1 = 11 / (3 * math.pi ** 2)
sizes = [int(a) for a in sys.argv[1:]] or [4, 6, 8, 12, 16]
prev = None
for s in sizes:
    t0 = time.time()
    h = float(os.environ.get("HSTEP", 0.02 * (s / 4) ** 2))
    Fa, c1a, c2a, wv = wall.F_of_s(s, eps=h, return_parts=True)
    Fb, c1b, c2b, _ = wall.F_of_s(s, eps=h / 2, return_parts=True)
    F = (16 * Fb - Fa) / 15
    c2 = (16 * c2b - c2a) / 15
    # E_G Q_J^2 = s^2 * Tr(G A'_a G A'_a)/2 = s^2 * c2   (theta = alpha/s, b cancels)
    EQJ2 = s ** 2 * c2
    gref = guide.get(s)
    gtxt = f" GUIDE={gref:.10f} diff={F-gref:+.2e}" if gref else ""
    slope = f" slope_vs_prev={(prev[1]-F)/math.log(s/prev[0]):.6f}" if prev else ""
    print(f"s={s}: F={F:.10f} (Richardson pair {Fa:.10f},{Fb:.10f}){gtxt}{slope} F+g1*log s={F+g1*math.log(s):.6f}")
    print(f"   F3: E_G Q_J^2/s^5={EQJ2/s**5:.6f}  E_G Q_J^2/(s^2 log s)={EQJ2/(s**2*math.log(s)):.4f}  "
          f"F7: rooted var/((s/3)(1-s^-3))-1={wv/(s/3*(1-s**-3))-1:+.2e}  [{time.time()-t0:.0f}s]", flush=True)
    prev = (s, F)
print("peak RSS MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20)
