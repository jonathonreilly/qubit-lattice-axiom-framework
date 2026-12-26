# Referee 2: U(1) zero-mode count.  dim ker(curl) = |L|-1+4, so Z ~ exp(-beta S_min) beta^{-(3|L|-3)/2} and
# a(D;2D) = 2 f(D,2D) - f(2D,2D) = (3/2) log beta + const, not 2 log beta.
import numpy as np, itertools, math
def curl(dims):
    st=list(itertools.product(*map(range,dims))); ix={v:i for i,v in enumerate(st)}; rows=[]
    for v in st:
        for m,r in itertools.combinations(range(len(dims)),2):
            a=list(v);a[m]=(a[m]+1)%dims[m]; b=list(v);b[r]=(b[r]+1)%dims[r]
            w=np.zeros(len(dims)*len(st)); d=len(dims)
            w[d*ix[v]+m]+=1; w[d*ix[tuple(a)]+r]+=1; w[d*ix[tuple(b)]+m]-=1; w[d*ix[v]+r]-=1; rows.append(w)
    return np.array(rows),len(st)
for dims in ((2,2,3,3),(2,2,3,4),(3,3,3,3)):
    M,N=curl(dims); r=np.linalg.matrix_rank(M,tol=1e-8); print("dims",dims,"|L|=%d links %d rank curl %d = 3|L|-3 = %d ; kernel %d = |L|+3 = %d"%(N,4*N,r,3*N-3,4*N-r,N+3))
# exact 2D check of the same counting (two axes only, kernel |L|-1+2, rank |L|-1): Z_2D = sum_n (I_n(b)e^{-b})^A,  a = 2 log Z(A) - log Z(2A)
from scipy.special import ive
def logZ(A,b): return math.log(sum(ive(abs(n),b)**A for n in range(-4000,4001)))
print("2D U(1): rank curl = |L|-1, so Z ~ b^{-(A-1)/2} and a(A->2A) ~ (1/2) log b; exact d a/d log b:")
for A in (9,18):
    a=lambda b:2*logZ(A,b)-logZ(2*A,b)
    print("  A=%d"%A,["%.4f"%((a(b*1.1)-a(b/1.1))/(2*math.log(1.1))) for b in (50,500,5000)])
