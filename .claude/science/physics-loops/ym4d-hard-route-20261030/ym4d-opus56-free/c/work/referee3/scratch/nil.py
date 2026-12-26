# nilpotent algebra: eps_i^2=0, i=1..4, coefficient arrays of length 16 (subsets)
# used to extract exact polarized derivatives at 0
PAIRS=[[ (a,m^a) for a in range(16) if (a&m)==a] for m in range(16)]
def add(a,b): return [x+y for x,y in zip(a,b)]
def mul(a,b):
    r=[0j]*16
    for m in range(16):
        s=0j
        for (p,q) in PAIRS[m]:
            s+=a[p]*b[q]
        r[m]=s
    return r
def scal(c,a): return [c*x for x in a]
ZERO=[0j]*16
ONE=[1+0j]+[0j]*15
def mzero(): return [[ZERO[:] for _ in range(3)] for _ in range(3)]
def mid(): return [[(ONE[:] if i==j else ZERO[:]) for j in range(3)] for i in range(3)]
def madd(A,B): return [[add(A[i][j],B[i][j]) for j in range(3)] for i in range(3)]
def mscal(c,A): return [[scal(c,A[i][j]) for j in range(3)] for i in range(3)]
def mmul(A,B):
    R=mzero()
    for i in range(3):
        for j in range(3):
            s=ZERO[:]
            for k in range(3):
                s=add(s,mul(A[i][k],B[k][j]))
            R[i][j]=s
    return R
def mexp(A):   # A has zero constant part -> nilpotent, A^5=0
    R=mid(); P=mid(); f=1.0
    for n in range(1,5):
        P=mmul(P,A); f*=n
        R=madd(R,mscal(1.0/f,P))
    return R
def mlog(M):   # M = 1 + N, N nilpotent
    N=madd(M,mscal(-1,mid()))
    R=mzero(); P=mid()
    for n in range(1,5):
        P=mmul(P,N)
        R=madd(R,mscal((-1)**(n+1)/n,P))
    return R
# J_k v = e_k x v
J=[None]*4
J[1]=[[0,0,0],[0,0,-1],[0,1,0]]
J[2]=[[0,0,1],[0,0,0],[-1,0,0]]
J[3]=[[0,-1,0],[1,0,0],[0,0,0]]
def lift(c,Jk): # c nil element times numeric matrix
    return [[scal(Jk[i][j],c) for j in range(3)] for i in range(3)]
def eps(i,c):   # c * eps_i, i=0..3
    r=[0j]*16; r[1<<i]=c; return r
