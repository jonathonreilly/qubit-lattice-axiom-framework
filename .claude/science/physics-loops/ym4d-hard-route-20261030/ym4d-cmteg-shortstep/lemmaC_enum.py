# Guide check of Lemma C (row 2235): brute-force enumeration on small cross-sections.
# Sigma = {0..d} x (Z/m)^2. Admissible links: vertical (t,y)-(t+1,y), 0<=t<d; horizontal at levels 1..d-1.
# Conditions on a link set G: (A) G contains some (0,y)-(1,y); (B) no interior site (1<=t<=d-1) has degree exactly 1.
# Claim: min |G| = min(3,d); for d>=4 every G of size 3 is a U; for d=3 a U or a column.
import itertools, sys
def run(m, d, maxsize):
    sites = [(t, a, b) for t in range(d+1) for a in range(m) for b in range(m)]
    edges = []
    for t in range(d):
        for a in range(m):
            for b in range(m):
                edges.append(((t,a,b),(t+1,a,b)))
    for t in range(1, d):
        for a in range(m):
            for b in range(m):
                edges.append(((t,a,b),(t,(a+1)%m,b)))
                edges.append(((t,a,b),(t,a,(b+1)%m)))
    bottom = [i for i,e in enumerate(edges) if e[0][0]==0 and e[1][0]==1]
    def ok(G):
        if not any(i in bottom for i in G): return False
        deg = {}
        for i in G:
            for s in edges[i]:
                if 1 <= s[0] <= d-1: deg[s] = deg.get(s,0)+1
        return all(v != 1 for v in deg.values())
    def kind(G):
        es = [edges[i] for i in G]
        vert = [e for e in es if e[0][0] != e[1][0]]
        hor = [e for e in es if e[0][0] == e[1][0]]
        if len(es)==3 and len(vert)==2 and len(hor)==1 and all(e[0][0]==0 for e in vert) and hor[0][0][0]==1:
            ys = {e[1] for e in vert}
            if ys == set(hor[0]): return 'U'
        if len(es)==d and len(vert)==d and len({(e[0][1],e[0][2]) for e in vert})==1: return 'column'
        return 'other'
    res = {}
    for k in range(1, maxsize+1):
        kinds = {}
        for G in itertools.combinations(range(len(edges)), k):
            if ok(G):
                kk = kind(G); kinds[kk] = kinds.get(kk,0)+1
        res[k] = kinds
    return len(edges), res
for (m,d) in [(3,2),(3,3),(3,4),(4,4),(3,5)]:
    ne, res = run(m, d, 3)
    print(f"m={m} d={d} links={ne} admissible sets by size: {res}  expected U count={2*m*m}, columns={m*m}")
