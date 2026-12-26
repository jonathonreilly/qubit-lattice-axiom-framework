# GUIDE (floats). Twisted self-avoiding walk sums in the constant-flux exterior of row 2130, sector 1.
# Run: python3 -I flux_guide.py flux_N14_t0.txt
import sys, math
saw = {}; br = {}
for line in open(sys.argv[1]):
    p = line.split()
    if p[0] == 'saw': saw.setdefault(int(p[2]), {})[int(p[3])] = int(p[4])
    if p[0] == 'bridge': br.setdefault(int(p[2]), {})[int(p[3])] = int(p[4])
def tw(d, t): return sum(c * math.cos(t * k) for k, c in d.items())
print("known SAW-free check: sum over all walks would be (2+4cos t)^n; here self-avoiding walks only")
for name, t in (("t=0", 0.0), ("t=pi/6", math.pi / 6), ("t=pi/12", math.pi / 12)):
    print(name)
    vals = {n: tw(saw[n], t) for n in sorted(saw)}
    for n in sorted(saw):
        if n >= 3:
            print("  n=%2d  c_n=%.6g  c_n/c_(n-1)=%.4f  sqrt(c_n/c_(n-2))=%.4f   bridges b_n=%.6g" % (
                n, vals[n], vals[n] / vals[n - 1], math.sqrt(vals[n] / vals[n - 2]), tw(br[n], t)))
