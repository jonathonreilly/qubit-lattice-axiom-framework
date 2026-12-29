"""Finite checks for TP260. Standard library. Run python3 paired260.py."""
from fractions import Fraction as F
from itertools import product
from math import log

def transpose(M):
    return list(zip(*M))

def mm(A, B):
    cols = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]

def kron(A, B):
    return [[u*v for u in a for v in b] for a in A for b in B]

def trace(A):
    return sum(r[i] for i, r in enumerate(A))

def scale(A, t):
    return [[t*x for x in r] for r in A]

def gram_features(u, v):
    assert u*u+v*v == 1
    f = [[F(1), F(0)], [u, v]]
    return kron(f, f)

def four_runs(A, B, T3, split=False):
    # Four first rows. Integrate each last row and each outgoing gauge flip.
    # Original successors (1)(234) and (12)(34), never collapsed.
    R = range(4)
    arcs = {}
    for x, p, q in product(R, repeat=3):
        total = 0
        for y in R:
            if split:
                cut = ((A[y][p]+A[3-y][p])*(B[y][q]+B[3-y][q]))/4
            else:
                cut = (A[y][p]*B[y][q]+A[3-y][p]*B[3-y][q])/2
            total += T3[x][y]*cut
        arcs[x, p, q] = total
    return sum(arcs[i, i, j]*arcs[j, k, i]*arcs[k, l, l]*arcs[l, j, k]
               for i, j, k, l in product(R, repeat=4))

def lifted():
    # Two spins, quotient by simultaneous flip, h=4, counting measure.
    # Raw C is the product of A and B. Their bit overlaps are positive,
    # so both factors are entrywise powers of the same chord kernel.
    a = gram_features(F(3,5), F(4,5))
    b = gram_features(F(5,13), F(12,13))
    A, B = (mm(m, transpose(m)) for m in (a, b))
    R = range(4)
    C = [[A[i][j]*B[i][j] for j in R] for i in R]
    T = [[(C[i][j]+C[i][3-j])/2 for j in R] for i in R]
    lam = sum(T[0])
    T3 = mm(T, mm(T, T))
    Wt = [[u*v for u in a[x] for v in b[x]] for x in R]
    assert mm(Wt, transpose(Wt)) == C
    rho = scale(mm(transpose(Wt), mm(T3, Wt)), 1/lam**4)
    rho2 = mm(rho, rho)
    def ptr(M, left):
        def idx(i,j):
            return (4*j+i) if left else (4*i+j)
        return [[sum(M[idx(i,k)][idx(j,k)] for k in R) for j in R] for i in R]
    U = trace(mm(rho, kron(ptr(rho2, False), ptr(rho, True))))
    V = trace(mm(rho, kron(ptr(rho, False), ptr(rho2, True))))
    assert four_runs(A, B, T3) == lam**16*U
    assert four_runs(B, A, T3) == lam**16*V
    assert four_runs(A, B, T3, split=True) != lam**16*U
    assert U != V
    J = [[F(1)]*4 for _ in R]
    assert four_runs(C, J, T3) == lam**16*trace(rho)*trace(mm(rho, rho2))
    assert four_runs(J, C, T3) == lam**16*trace(rho2)**2
    # Exact Walsh expansion, squared norms carry the eigenvector divisors.
    vals, matrices = [], []
    for s in ((1,1,1,1), (1,-1,-1,1)):
        t = sum(u*v for u,v in zip(T[0], s))
        vals.append(t)
        flat = mm([[F(x,2) for x in s]], Wt)[0]
        matrices.append([flat[4*i:4*i+4] for i in R])
    x = [(t/lam)**4 for t in vals]
    D = {}
    for i,j,k in product(range(2), repeat=3):
        m = mm(transpose(matrices[j]), mm(matrices[i], transpose(matrices[k])))
        D[i,j,k] = sum(e*e for row in m for e in row)/(vals[i]*vals[j]*vals[k])
    t3 = [D[i,i,i] for i in (0,1)]
    for (i,j,k), val in D.items():
        assert val**3 <= t3[i]*t3[j]*t3[k]
    assert U == sum(x[i]*x[j]**2*x[k]*v for (i,j,k),v in D.items())
    assert V == sum(x[i]*x[j]*x[k]**2*v for (i,j,k),v in D.items())
    w1 = float(x[1])*float(t3[1]/t3[0])**(1/3)
    assert abs(log(float(U/V))) <= log(1+(1+w1)*w1*(1-float(x[1])))+1e-14
    print("Four runs agree exactly. Independent gauge replacements fail.")
    print("Paired log ratio at the split %.9g" % log(float(U/V)))

def reversal():
    # Directly expand all six bit indices of the three matrix elements.
    # Each special-state flag multiplies the amplitude by the indicated
    # rational power of 2. A 50th power clears every root exactly.
    a, b, p = F(1,2**99), F(1,2), F(89,100)
    normal = 5+4*a*b
    def entries(i):
        if i:
            return [(0, 0, F(1))]
        return [(j, k, F((2-j)*(2-k), 1)/normal) for j,k in product(range(2),repeat=2)]
    def bit(u, v, w):
        x,y,t = u
        r,s,j = v
        f,g,k = w
        return t*j*k*a**((x!=s)+(y!=r)+(f!=g))*b**((x!=g)+(y!=f)+(r!=s))
    first, second = {}, {}
    for i, j, k in product(range(2), repeat=3):
        d = sum(bit(*e) for e in product(entries(i),entries(j),entries(k)))
        flag50 = F(1,2**(99*(i!=j)+(i!=k)))
        first[i,j,k] = (d*p**(i+2*j+k))**50 * flag50
        second[i,j,k] = (d*p**(i+j+2*k))**50 * flag50
    assert max(first.values()) < F(651,1000)**50
    assert second[1,1,0] > F(66,100)**50
    assert max(first.values()) < max(second.values())
    print("Leading bases %.9g %.9g" % tuple(float(max(m.values()))**.02 for m in (first,second)))

if __name__ == "__main__":
    lifted()
    reversal()

