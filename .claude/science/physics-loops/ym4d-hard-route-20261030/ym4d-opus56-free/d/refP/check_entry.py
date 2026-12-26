# Referee P. (1) the 4x4 symbol Q = d* W d + D D*, W(q) a REAL-kernel hermitian 6x6 symbol, W(0) = w.1 :
# is (Q^{-1})_{11} = 1/(w lap) + O(1/|k|) at k = (0, pi/(2s), p3, p4)?   uniformly over random W
# (2) is |k|.|difference| bounded, and is it really of order 1/|k| (i.e. not better) when W has a linear term
import cmath, math, random
random.seed(7)
PL=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def D(k): return [cmath.exp(1j*k[m])-1 for m in range(4)]
def curl(k):
    d=D(k); M=[[0j]*4 for _ in range(6)]
    for a,(m,n) in enumerate(PL):
        M[a][n]+=d[m]; M[a][m]-=d[n]
    return M
def mm(A,B): return [[sum(A[i][l]*B[l][j] for l in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[A[i][j].conjugate() for i in range(len(A))] for j in range(len(A[0]))]
def inv(A):
    n=len(A); M=[list(A[i])+[1.0+0j if i==j else 0j for j in range(n)] for i in range(n)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
        z=M[c][c]; M[c]=[x/z for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [row[n:] for row in M]
def randW(nterms=5,size=0.03):
    # W(q) = w + sum_j [ A_j (e^{i q.n_j}-1) + h.c. ], A_j real 6x6 => real kernel, hermitian symbol, W(0)=w
    T=[]
    for _ in range(nterms):
        n=[random.randint(-2,2) for _ in range(4)]
        A=[[random.uniform(-size,size) for _ in range(6)] for _ in range(6)]
        T.append((n,A))
    w=random.uniform(0.5,2.0)
    def W(q):
        M=[[complex(w if i==j else 0) for j in range(6)] for i in range(6)]
        for n,A in T:
            z=cmath.exp(1j*sum(q[a]*n[a] for a in range(4)))-1
            for i in range(6):
                for j in range(6):
                    M[i][j]+=A[i][j]*z+A[j][i]*z.conjugate()
        return M
    return w,W
def lap(k): return sum(4*math.sin(x/2)**2 for x in k)
def Q(k,W):
    d=curl(k); DD=D(k)
    M=mm(dag(d),mm(W(k),d))
    for i in range(4):
        for j in range(4): M[i][j]+=DD[i]*DD[j].conjugate()
    return M
worst=[]
for trial in range(12):
    w,W=randW()
    line=[]
    for s in (8,32,128,512):
        mx=0
        for _ in range(40):
            P3=random.uniform(-6,6); P4=random.uniform(-6,6)
            k=(0.0,random.choice((-1,1))*math.pi/(2*s),P3/s,P4/s)
            e=inv(Q(k,W))[0][0]
            nk=math.sqrt(sum(x*x for x in k))
            mx=max(mx,abs(e-1/(w*lap(k)))*nk)
        line.append(mx)
    worst.append(line)
print('sup |k| |(Q^-1)_11 - 1/(w lap)| for s = 8,32,128,512 (12 random W):')
for l in worst: print('   ',['%.4f'%x for x in l])
# orthogonality: with W = w.1 the entry is exact when k1 = 0, and not when k1 != 0
w=1.7; W1=lambda q:[[complex(w if i==j else 0) for j in range(6)] for i in range(6)]
k=(0.0,0.3,0.2,-0.5); print('W=w, k1=0:',abs(inv(Q(k,W1))[0][0]-1/(w*lap(k))))
k=(0.4,0.3,0.2,-0.5); print('W=w, k1=0.4:',abs(inv(Q(k,W1))[0][0]-1/(w*lap(k))))
