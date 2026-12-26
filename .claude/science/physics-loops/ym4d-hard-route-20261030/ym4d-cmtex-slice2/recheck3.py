# Further checks of round 1's inputs to D(P) <= B_sq (cmtex-slice.md L89-L116, L544-L575), exact integers.
from collections import Counter
import math, sys
L = 8
def add(v, i, sg):
    w = list(v); w[i] = (w[i]+sg) % L; return tuple(w)
def selected(lk):
    v, i = lk
    j, k = [a for a in range(3) if a != i]
    return (v[j] % 2) != (v[k] % 2)
sites = [(x,y,z) for x in range(L) for y in range(L) for z in range(L)]
faces = []
for v in sites:
    for i in range(3):
        for j in range(i+1,3):
            ls = [(v,i), (add(v,i,1),j), (add(v,j,1),i), (v,j)]
            sel = [l for l in ls if selected(l)]; uns = [l for l in ls if not selected(l)]
            faces.append((tuple(sel), frozenset(uns)))
adj = {}
for fi,(sel,uns) in enumerate(faces):
    a, b = sel
    adj.setdefault(a, []).append((b, fi)); adj.setdefault(b, []).append((a, fi))
# (a) squared row norms of B^j (paths of j arcs after the first arc f0), base and lifted
def rownorm(f0, j):
    (a, b), _ = faces[f0]
    base = Counter(); lift = Counter()
    def dfs(node, last, depth, mark):
        if depth == j:
            base[(last, node)] += 1; lift[(last, node, mark)] += 1; return
        for nb_, fi in adj[node]:
            if fi == last: continue
            dfs(nb_, fi, depth+1, mark ^ faces[fi][1])
    dfs(b, f0, 0, frozenset())
    return sum(c*c for c in base.values()), sum(c*c for c in lift.values())
c = {4:1, 6:2, 8:25, 10:130}; c0 = {4:0, 6:2, 8:1, 10:10}
def D(j, cs): return 3**j + 2*sum((j-i)*3**(j-1-i)*4*cs[2*i] for i in range(2, j))
for j in (4,5,6):
    vals = {rownorm(f0, j) for f0 in (0, 5, 901)}
    assert len(vals) == 1
    nb, nl = vals.pop()
    print("j=%d: squared row norm of B^j: base %d (round 1 bound %d), lifted %d (bound %d)  ok=%s" % (j, nb, D(j,c), nl, D(j,c0), nb <= D(j,c) and nl <= D(j,c0)))
# (b) exact cyclic counts at m = 12, 14
def count(f0, m):
    (a, b), _ = faces[f0]
    tot = 0; zero = 0
    def dfs(node, last, depth, mark):
        nonlocal tot, zero
        if depth == m:
            if node == a and last != f0:
                tot += 1
                if not mark: zero += 1
            return
        for nb_, fi in adj[node]:
            if fi == last: continue
            dfs(nb_, fi, depth+1, mark ^ faces[fi][1])
    dfs(b, f0, 1, faces[f0][1])
    return tot, zero
for m in (12, 14):
    t, z = count(0, m)
    print("m=%d: C_m=%d (tail bound 4265*3^(m-12)=%d), zero mark %d (tail bound %d)  ok=%s" % (m, t, 4265*3**(m-12), z, 1289*3**(m-12), t <= 4265*3**(m-12) and z <= 1289*3**(m-12)))
# (c) four-cycles of G and their marks
cyc4 = set()
for f0 in range(len(faces)):
    (a, b), _ = faces[f0]
    for n1, f1 in adj[b]:
        if f1 == f0: continue
        for n2, f2 in adj[n1]:
            if f2 == f1: continue
            for n3, f3 in adj[n2]:
                if f3 == f2 or n3 != a or f3 == f0: continue
                cyc4.add(frozenset((f0,f1,f2,f3)))
marks = Counter()
for cy in cyc4:
    mk = frozenset()
    for f in cy: mk = mk ^ faces[f][1]
    marks[mk] += 1
print("four-cycles of G: %d; distinct marks: %d; mark sizes: %s" % (len(cyc4), len(marks), sorted(set(len(m) for m in marks))))
# (d) face price numbers
def V(w): return w/(4+w*w/(6+w*w/8))
a_ = 73/10000; b_ = 0.85; t = b_+2*a_; g = 1.007
print("t=%.4f  g*V(t)=%.5f <= 0.212: %s   (2/3)t/4=%.4f" % (t, g*V(t), g*V(t) <= 0.212, (2/3)*t/4))
dl = 2*a_*t/4
print("delta=%.6f  (1-2d)/(1-d)=%.5f  1/(1-2d)=%.5f < g" % (dl, (1-2*dl)/(1-dl), 1/(1-2*dl)))
print("n=1: 1/t+t/6+0.22=%.4f ; n=2: 1/t+(t/8+0.22)/2=%.4f" % (1/t+t/6+0.22, 1/t+(t/8+0.22)/2))
pp = 1+(a_+8e-6); pm = 1-(a_+8e-6)
d1 = (pp/pm)**2*(a_/2+8e-6)/pm**2
print("n=1 first derivative bound %.5f a, needed <= C_1 (4/3) a with C_1 > 0.4: %.5f a ; mixed: %.4f a^2 <= %.4f a^2" % (d1/a_, 0.4*4/3, 2.5*((pp/pm)*(a_/2+8e-6)/pm**2)**2/a_**2, 0.4*((4/3)**2+0.51)))
print("r e^{theta+8 b*}: %.5f < 0.24" % (0.212*math.exp(0.1+8*0.0024)))
