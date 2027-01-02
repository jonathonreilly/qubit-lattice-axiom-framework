"""G6 (exact enumeration). One row of the even periodic lattice: spatial side N, colors (direction, parities of the start site).
FAIL if a plaquette of the 4D lattice contains two links of this row with one color, or a link has other than 6 plaquettes (4 spatial, 2 temporal),
or the number of colors is not 24. For odd N the failure must appear (control that the test can fail)."""
import itertools
def run(N):
    e=[(1,0,0),(0,1,0),(0,0,1)]
    add=lambda x,d:tuple((x[i]+e[d][i])%N for i in range(3))
    col=lambda x,d:(d,tuple(c%2 for c in x))
    clash=0; inc={}
    for x in itertools.product(range(N),repeat=3):
        for a,b in ((0,1),(0,2),(1,2)):
            E=[(x,a),(add(x,a),b),(add(x,b),a),(x,b)]
            c=[col(*z) for z in E]; clash+=len(set(c))<4
            for z in E: inc[z]=inc.get(z,0)+1
    colors={col(x,d) for x in itertools.product(range(N),repeat=3) for d in range(3)}
    return clash,set(v+2 for v in inc.values()),len(colors)
for N in (4,6,8,5): print('N',N,'clashes %d, plaquettes per link %s, colors %d'%run(N))
