# near-saturation test of Lemma B.2: F_k = 1 + eps*G_k, G_k random functions on S^Q (incl. boundary spins)
import random, math
random.seed(11)
s=2; N0=N1=2; n0=s*N0; n1=s*N1
def fold(k,z):
    return tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%n for m,n in ((0,n0),(1,n1)))
Q=[(a,b) for a in range(3) for b in range(3)]; cells=[(a,b) for a in range(2) for b in range(2)]
site={(a,b):a*n1+b for a in range(n0) for b in range(n1)}
maps={k:[site[fold(k,z)] for z in Q] for k in cells}
edges=[]
for a in range(n0):
    for b in range(n1):
        edges.append((site[(a,b)],site[((a+1)%n0,b)])); edges.append((site[(a,b)],site[(a,(b+1)%n1)]))
nt=12
W=[[math.exp(random.uniform(-1.2,1.2)) for _ in range(3)] for _ in range(nt)]
eps=0.05
F=[]
for t in range(nt):
    kind=t%3
    base=[random.gauss(0,1) for _ in range(512)]
    fs=[]
    for i in range(4):
        if kind==0: g=[random.gauss(0,1) for _ in range(512)]
        elif kind==1: g=[b+0.3*random.gauss(0,1) for b in base]
        else:            # depends on the boundary spins only
            r={}
            g=[]
            for c in range(512):
                key=c & ~(1<<4)
                r.setdefault(key,random.gauss(0,1)); g.append(r[key])
        fs.append([math.exp(eps*x) for x in g])
    F.append(fs)
acc=[[0.0]*6 for _ in range(nt)]
for conf in range(1<<16):
    bits=[(conf>>i)&1 for i in range(16)]
    n00=n11=n01=0
    for x,y in edges:
        q=bits[x]+bits[y]
        if q==0:n00+=1
        elif q==2:n11+=1
        else:n01+=1
    cd=[]
    for k in cells:
        c=0
        for p in maps[k]: c=2*c+bits[p]
        cd.append(c)
    for t in range(nt):
        a,b,c=W[t]; w=a**n00*b**n01*c**n11; f=F[t]; A=acc[t]
        A[0]+=w; A[1]+=w*f[0][cd[0]]*f[1][cd[1]]*f[2][cd[2]]*f[3][cd[3]]
        for i in range(4):
            fi=f[i]; A[2+i]+=w*fi[cd[0]]*fi[cd[1]]*fi[cd[2]]*fi[cd[3]]
for t in range(nt):
    A=acc[t]; l=math.log(A[1]/A[0]); r=sum(math.log(A[2+i]/A[0]) for i in range(4))/4
    print("kind",t%3,"log lhs %.8f  log rhs %.8f  rhs-lhs %.3e"%(l,r,r-l), "OK" if r>=l-1e-13 else "VIOLATION")
