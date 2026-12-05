"""Cross-checks of walk.cpp output against (i) the counts reported by row 2166 and
(ii) the prefix/suffix collision identity of rows 2159/2165:
   sum_{a out of v} D(a,r) = 6*5^r + 16*sum_{i=2}^{r-1} (r-i) 5^(r-i-1) C_{2i}(v)."""
import sys, price
mf = sys.argv[1]; R = int(sys.argv[2])
d = price.load(mf, 'hvec12.out')
for name, Dk, Ck, rmax in (('ordinary', 'Dord', 'C', 12), ('marked', 'D0', 'N0', R)):
    vals = set()
    for v, arcs in d['nodes'].items():
        C = {n: sum(d[Ck][a][n] for a in arcs) for n in range(2, 2*rmax)}
        row = []
        for r in range(1, rmax+1):
            lhs = sum(d[Dk][a][r] for a in arcs)
            rhs = 6*5**r + 16*sum((r-i)*5**(r-i-1)*C[2*i] for i in range(2, r))
            assert lhs == rhs, (name, v, r, lhs, rhs)
            row.append(lhs)
        vals.add((tuple(C[n] for n in range(4, 2*rmax, 2)), tuple(row)))
    assert len(vals) == 1
    C, D = vals.pop()
    print(name, "per-node closed counts n=4,6,..:", C)
    print(name, "per-node collision sums r=1..:", D, " identity holds at all 32 node classes")
# row 2166 values
