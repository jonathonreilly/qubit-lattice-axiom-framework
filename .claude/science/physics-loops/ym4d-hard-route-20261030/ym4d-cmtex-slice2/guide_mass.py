# GUIDE (floating point): one-insertion mass per selected link, section 7 of cmtex-slice-r2.md.
import numpy as np, math, sys, time
L = 8
def add(v, i, sg):
    w = list(v); w[i] = (w[i]+sg) % L; return tuple(w)
def selected(v, i):
    j, k = [a for a in range(3) if a != i]
    return (v[j] % 2) != (v[k] % 2)
sites = [(x,y,z) for x in range(L) for y in range(L) for z in range(L)]
sel_links = [(v,i) for v in sites for i in range(3) if selected(v,i)]
idx = {l:n for n,l in enumerate(sel_links)}
n = len(sel_links)
A = np.zeros((n,n))
for v in sites:
    for i in range(3):
        for j in range(i+1,3):
            ls = [(v,i), (add(v,i,1),j), (add(v,j,1),i), (v,j)]
            s = [l for l in ls if selected(*l)]
            a, b = idx[s[0]], idx[s[1]]
            A[a,b] += 1; A[b,a] += 1
vv = 0.212
N = (1-vv*vv)*np.linalg.inv(np.eye(n) - vv*A + 3*vv*vv*np.eye(n))
print("selected links:", n, " N diag: %.5f  N nearest: %.5f  row sum: %.4f" % (N[0,0], N[0][A[0]>0][0], N[0].sum()))
s_ = 0.85
def I(nn, s, terms=60):
    h = s/2.0; t = h**nn/math.factorial(nn); tot = 0.0
    for k in range(terms):
        tot += t; t *= h*h/((k+1)*(nn+k+1))
    return tot
u = I(2,s_)/I(1,s_)
# root: a selected link traversed from its base site in the + direction
root = sel_links[0]; v0, i0 = root
def torus_dist(a, b):
    return sum(min((a[c]-b[c]) % L, (b[c]-a[c]) % L) for c in range(3))
def run(lmax):
    res = {l: [0, 0.0, 0.0, {}] for l in range(6, lmax+1, 2)}   # count, G1, plain sum of 2u^l, hist of k
    start = v0
    first = add(v0, i0, 1)
    def close(steps):
        l = len(steps)
        selpos = [(st[0], st[1], st[2]) for st in steps]
        nodes = []
        for (v,i,sg) in steps:
            base = v if sg > 0 else add(v,i,-1)
            if selected(base, i): nodes.append(idx[(base,i)])
        k = len(nodes)
        wa = 1.0; wb = 1.0
        for j in range(0, k, 2):
            wa *= 2*N[nodes[j], nodes[j+1]]
            wb *= 2*N[nodes[j+1], nodes[(j+2) % k]]
        r = res[l]
        r[0] += 1; r[1] += 2*u**l*math.sqrt(wa*wb); r[2] += 2*u**l
        r[3][k] = r[3].get(k, 0) + 1
    def dfs(v, last, steps, depth):
        for i in range(3):
            for sg in (1,-1):
                if (i,-sg) == last: continue
                w = add(v,i,sg)
                st = steps+[(v,i,sg)]
                d = depth+1
                if w == start and d >= 6 and d % 2 == 0 and (i,-sg) != (i0,1) and d <= lmax:
                    # closing step must not reverse into the first step: first step is (i0,+1) from start
                    close(st)
                if d < lmax and torus_dist(w, start) <= lmax-d:
                    dfs(w, (i,sg), st, d)
    dfs(first, (i0,1), [(v0,i0,1)], 1)
    return res
t0 = time.time()
lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
res = run(lmax)
prev = None
tot = 0.0
for l in sorted(res):
    c, g1, plain, hist = res[l]
    tot += g1
    print("l=%2d: rooted walks through the link (first step fixed)=%8d  G1=%.6e  plain 2u^l sum=%.6e  ratio to previous G1=%s  k-hist=%s" % (
        l, c, g1, plain, ("%.3f" % (g1/prev)) if prev else "-", dict(sorted(hist.items()))))
    prev = g1
print("sum of G1 through l=%d: %.6e   (u=%.6f, v=%.3f)  time %.0f s" % (lmax, tot, u, vv, time.time()-t0))
