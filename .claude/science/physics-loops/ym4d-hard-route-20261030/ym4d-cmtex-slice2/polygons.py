# Check of 4.4 on (Z/8)^3: every simple cycle of length 4, 6, 8 has an even number of selected links,
# and their traversal signs (even->odd = +) alternate. Histogram of the number of selected links.
# Exact integer enumeration.
from collections import Counter
L = 8
E = [(1,0,0),(0,1,0),(0,0,1)]
def add(v, i, sg):
    w = list(v); w[i] = (w[i]+sg) % L; return tuple(w)
def selected(v, i):
    # link from v in direction +-i: the other two coordinates of v (unchanged along the link)
    j, k = [a for a in range(3) if a != i]
    return (v[j] % 2) != (v[k] % 2)
def parity(v): return sum(v) % 2
def enum(start, m):
    out = []
    def dfs(v, depth, visited, last, steps):
        for i in range(3):
            for sg in (1,-1):
                if last is not None and (i,-sg) == last: continue
                w = add(v,i,sg)
                st = steps+[(v,i,sg)]
                if depth == m-1:
                    if w == start: out.append(st)
                    continue
                if w in visited: continue
                visited.add(w); dfs(w, depth+1, visited, (i,sg), st); visited.discard(w)
    dfs(start, 0, {start}, None, [])
    return out
bases = [(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)]
for m in (4,6,8):
    hist = Counter(); bad = 0; tot = 0; wind = Counter()
    for s in bases:
        for st in enum(s, m):
            tot += 1
            signs = []
            disp = [0,0,0]
            for (v,i,sg) in st:
                disp[i] += sg
                if selected(v,i):
                    signs.append(+1 if parity(v) == 0 else -1)   # step leaves v: even->odd is +
            k = len(signs)
            winding = any(d != 0 for d in disp)
            if k % 2: bad += 1
            if any(signs[j] == signs[(j+1) % k] for j in range(k)) and k > 0: bad += 1
            hist[(k, winding)] += 1
    # each cycle is counted 2m times over the torus; base cell covers 1/64 of the sites
    print("length %d: rooted oriented walks from the 8 base sites: %d; violations of evenness/alternation: %d" % (m, tot, bad))
    for (k, w), c in sorted(hist.items()):
        ncyc = c*64/(2*m)
        print("   selected links k=%d, %s: %d cycles on the torus" % (k, "winding" if w else "contractible", round(ncyc)))
