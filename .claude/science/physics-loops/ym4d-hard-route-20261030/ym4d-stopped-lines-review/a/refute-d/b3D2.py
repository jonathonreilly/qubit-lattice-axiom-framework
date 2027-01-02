import re, math, collections
pat = re.compile(r"L=(\d) beta=([\d.]+) D=(\d) s=([\d.]+).*dPhi/ds=(-?[\d.]+) \+- ([\d.]+)")
W = collections.defaultdict(list)
for line in open("b3D2-wilson.log"):
    m = pat.search(line)
    b = {"2.438":2.4375,"2.562":2.5625,"2.312":2.3125}.get(m.group(2), float(m.group(2)))
    W[b].append((float(m.group(5))/b, float(m.group(6))/b))
nodes = {}
for b, L in W.items():
    w = [1/e**2 for _, e in L]; nodes[b] = (sum(v*x for (v, _), x in zip(L, w))/sum(w), sum(w)**-.5)
bs = sorted(nodes)
print("Wilson nodes dPhi/dbeta (side 6):")
for b in bs: print("  %.4f %8.1f +- %.1f  (%d runs)" % (b, *nodes[b], len(W[b])))
def trap(top, use):
    x = [b for b in use if b <= top + 1e-9]; c = [0.0]*len(x)
    for i in range(len(x)-1):
        h = x[i+1]-x[i]; c[i] += h/2; c[i+1] += h/2
    return sum(ci*nodes[b][0] for ci, b in zip(c, x)), math.sqrt(sum((ci*nodes[b][1])**2 for ci, b in zip(c, x)))
M = collections.defaultdict(dict)
for line in open("b3D2-map.log"):
    m = pat.search(line); M[float(m.group(2))][round(float(m.group(4))*8)] = (float(m.group(5)), float(m.group(6)))
simp = [1,4,2,4,2,4,2,4,1]
coarse = [b for b in bs if abs(b*8 - round(b*8)) < 1e-9]
print("beta | Wilson side 6 (fine) | Wilson side 6 (h=1/8) | map side 2 | map - Wilson | sigma")
for b in (2.0, 2.25, 2.5, 2.75, 3.0):
    n = M[b]; mp = sum(simp[k]*n[k][0] for k in range(1,9))/24; em = math.sqrt(sum((simp[k]*n[k][1]/24)**2 for k in range(1,9)))
    w, ew = trap(b, bs); w2, _ = trap(b, coarse)
    print("%.2f | %6.2f(%.2f) | %6.2f | %6.2f(%.2f) | %6.2f(%.2f) | %.1f" % (b, w, ew, w2, mp, em, mp-w, math.hypot(ew, em), (mp-w)/math.hypot(ew, em)))
