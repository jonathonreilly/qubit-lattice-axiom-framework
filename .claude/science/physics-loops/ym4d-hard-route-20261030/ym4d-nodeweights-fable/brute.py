# Independent check of bridges.c by the definitions, on walks listed one by one.
# Run: python3 -I brute.py out_N10_h0.txt 7
# Uses graph.py (colour formula and plaquette rule), not the neighbour table of bridges.c.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I drops the script folder
from graph import table

def run(fn, NMAX, hax=0):
    T = table()
    def nb(v):
        z, i = v
        key = (tuple(x & 1 for x in z), i)
        return [(tuple(z[k] + d[k] for k in range(4)), i2) for d, i2 in T[key]]
    def h(v):
        return 2 * v[0][hax] + (1 if v[1] == hax else 0)
    def tid(v):
        z, i = v
        return sum((z[k] & 1) << k for k in range(4)) * 4 + i
    res = {}
    for key in sorted(T, key=lambda k: tid(k)):
        start = key
        lam = {}; br = [0] * (NMAX + 1); above = [0] * (NMAX + 1)
        walk = [start]; seen = {start}
        def rec():
            n = len(walk) - 1
            if n >= 1:
                hs = [h(v) for v in walk]
                if min(hs[1:]) > hs[0]:
                    above[n] += 1
                    if max(hs[1:]) <= hs[n]:          # bridge, by definition
                        br[n] += 1
                        cut = False
                        for j in range(1, n):         # cut index, by definition
                            if max(hs[:j + 1]) <= hs[j] and min(hs[j + 1:]) > hs[j]:
                                cut = True; break
                        if not cut:
                            lam.setdefault(tid(walk[n]), [0] * (NMAX + 1))[n] += 1
            if n == NMAX:
                return
            for w in nb(walk[-1]):
                if w not in seen:
                    seen.add(w); walk.append(w); rec(); walk.pop(); seen.discard(w)
        rec()
        res[tid(start)] = (lam, br, above)
    # compare with the C output
    cur = None; bad = 0; lines = 0
    for line in open(fn):
        p = line.split()
        if p[0] == 'type':
            cur = int(p[1])
        elif p[0] == 'lambda':
            got = res[cur][0].get(int(p[1]), [0] * (NMAX + 1))[1:]
            exp = [int(x) for x in p[2:2 + NMAX]]
            lines += 1; bad += got != exp
        elif p[0] == 'bridges':
            lines += 1; bad += res[cur][1][1:] != [int(x) for x in p[1:1 + NMAX]]
        elif p[0] == 'above':
            lines += 1; bad += res[cur][2][1:] != [int(x) for x in p[1:1 + NMAX]]
    # every brute-force end type must appear in the C file as well
    cfile = set()
    cur = None
    for line in open(fn):
        p = line.split()
        if p[0] == 'type': cur = int(p[1])
        elif p[0] == 'lambda': cfile.add((cur, int(p[1])))
    missing = [(a, b) for a in res for b in res[a][0] if (a, b) not in cfile and any(res[a][0][b])]
    print("start types", len(res), "lines compared", lines, "mismatches", bad, "end types missing in C file", len(missing))
    print("PASS" if bad == 0 and not missing and len(res) == 32 else "FAIL")

if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]))
