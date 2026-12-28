"""RA252 finite controls. Standard library only. No Wilson ensemble is sampled."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import cos, pi, sin

def matrix_product(a, b):
    return [[sum(u*v for u,v in zip(row,col)) for col in zip(*b)] for row in a]

def path_check():
    # A symmetric positive kernel with Perron (1,2), lambda=7.
    T = [[3,2],[2,6]]
    psi = [1,2]
    stationary = [Q(1,5),Q(4,5)]
    P = [[Q(T[i][j]*psi[j],7*psi[i]) for j in range(2)] for i in range(2)]
    assert all(sum(row)==1 for row in P)
    assert sum(P[0]) != Q(sum(T[0]),7)  # the ratio matters
    assert all(stationary[i]*P[i][j] == stationary[j]*P[j][i]
               for i,j in product(range(2),repeat=2))
    # Outer marks occupy bonds 0 and 4. Middle mask on bond 2, one free
    # step either side. Compute directly and then by split predictions.
    a = [[1,0],[3,2]]
    c = [[4,2],[1,0]]
    raw = Q(0)
    for z in product(range(2),repeat=6):
        mass = stationary[z[0]]
        for i,j in zip(z,z[1:]):
            mass *= P[i][j]
        raw += mass*a[z[0]][z[1]]*c[z[4]][z[5]]*(z[2:4]==(0,1))
    left = [[sum(P[j][i]*a[i][j] for i in range(2)) for j in range(2)]]
    right = [[sum(P[i][j]*c[i][j] for j in range(2))] for i in range(2)]
    mask = [[0,P[0][1]],[0,0]]
    K = matrix_product(matrix_product(P,mask),P)
    initial = [[x*y for x,y in zip(stationary,left[0])]]
    assert raw == matrix_product(matrix_product(initial,K),right)[0][0]
    assert raw != matrix_product(matrix_product(initial,mask),right)[0][0]
    # g(X_0,X_1). A separate reflected copy about zero and a forward
    # anchor at d have d intervening transitions, not d-1.
    d = 3
    pair = Q(0)
    for z in product(range(2),repeat=d+3):
        mass = stationary[z[0]]
        for i,j in zip(z,z[1:]):
            mass *= P[i][j]
        pair += mass*a[z[1]][z[0]]*a[z[-2]][z[-1]]
    g = [[sum(P[i][j]*a[i][j] for j in range(2))] for i in range(2)]
    old = g
    for _ in range(d-1):
        old = matrix_product(P,old)
    w = [[stationary[i]*g[i][0] for i in range(2)]]
    assert pair == matrix_product(w,matrix_product(P,old))[0][0]
    assert pair != matrix_product(w,old)[0][0]

def grid_check():
    # 3^4 points. Enumerate both endpoint choices for each coordinate
    # and test every possible added point by an explicit triple search.
    grid = set(product(range(3),repeat=4))
    for coords in product(list(combinations(range(3),2)),repeat=4):
        support = set(product(*coords))
        assert len(support)==16
        for added in grid-support:
            occ = support | {added}
            # Construct the three witnesses without counting cardinalities.
            assert any(all(any(z[j]==v for z in occ) for v in range(3))
                       for j in range(4))
    # Omitting a direction allows three 8-point sheets.
    bad = set(product(range(3), range(2), range(2), range(2)))
    assert len(bad)==24 and all(len({z[j] for z in bad})==2 for j in range(1,4))
    # Direct counts versus the product of four triangular factors.
    counts = {}
    for u,v in product(grid,repeat=2):
        h = tuple(a-b for a,b in zip(u,v))
        counts[h] = counts.get(h,0)+1
    for h,n in counts.items():
        approx = 1
        for x in h:
            approx *= 3-abs(x)
        assert n==approx
    # An exact finite law with one very large extra occupied label.
    # The large label by itself must not be charged to a triple at full cost.
    labels = list(product(range(2),repeat=4))+[(2,0,0,0)]
    for k in (2,5,17):
        a = [Q(1,17)]*16+[Q(k)]
        eta = Q(1,3)
        big = [i for i,x in enumerate(a) if x>=eta*max(a)]
        assert len(big)==1
        assert sum(a)**2 <= (4+len(labels)*eta)**2*sum(x*x for x in a)

def spectral_check():
    for n in range(1,4097):
        # integral-interval worst right endpoint is n+1
        assert 16*(n*(n+1)//2)**2 >= (n+1)**4
    # The first interval needs 16 with this continuous endpoint estimate.
    assert 15*(1*(1+1)//2)**2 < 2**4
    # Torus Fourier inversion at unit lag, exact polynomial density
    # |1+2z^2-z^3|^2 / 6, independently evaluated on roots of unity.
    coeff = [1,0,2,-1]
    autocorr = [sum(coeff[i]*coeff[i+j] for i in range(4-j)) for j in range(4)]
    A = autocorr[0] + 2*sum(abs(a) for a in autocorr[1:])
    for n in range(100):
        y = 2*pi*n/100
        square = abs(sum(a*complex(cos(k*y),sin(k*y)) for k,a in enumerate(coeff)))**2
        series = autocorr[0]+2*sum(autocorr[j]*cos(j*y) for j in (1,2,3))
        assert abs(square-series)<1e-10 and square<=A+1e-12
    for K in (1,2,3,9,40):
        for j in range(31):
            p = 2*j/(30*K)
            gram = abs(sum(complex(cos(a*p),sin(a*p)) for a in range(K)))**2/K
            fourier = sum((1-abs(a)/K)*cos(a*p) for a in range(1-K,K))
            assert abs(gram-fourier)<1e-11 and gram>=4*K/pi**2-1e-11
    # Leaving the cone can send the kernel to zero.
    assert abs(sum(cos(2*pi*a/8) for a in range(8)))<1e-12
    for n in (1,5,40,100):
        energies = [Q(1,2**i) for i in range(1,n+1)]
        inv4 = sum(x**5/64/x**4 for x in energies)
        shifted = sum(x**4/64/x**4 for x in energies)
        assert inv4 == (1-Q(1,2**n))/64
        assert shifted == Q(n,64)
        assert (2*Q(22,7))**3*inv4 < 16
        assert sum(x**4/64/x for x in energies) < Q(1,64)
    # A two-level waiting law and its tensorized gapless counterpart.
    for j in (1,3,10,100):
        m = 16
        r = Q(m*j,m*j+1)
        assert 1-Q(1,j) <= r**m <= Q(j,j+1)

if __name__ == '__main__':
    path_check()
    grid_check()
    spectral_check()
    print('RA252: normalized path, grid, Fejer and inverse-moment controls passed')
