import re,io,sys
F={2:-0.21994048,3:-0.50964895,4:-0.79145462}
for l in io.open(sys.argv[1]):
    m=re.match(r"P=(\d) T=\d b=([\d.]+) n=\d+\s+H=([\d.]+) \+- ([\d.]+)",l)
    if not m: continue
    s=int(m[1]);b=float(m[2]);H=float(m[3]);e=float(m[4])
    print("s=%d b=%-4g  c=b(H-b-F)= %.3f +- %.3f"%(s,b,b*(H-b-F[s]),b*e))
