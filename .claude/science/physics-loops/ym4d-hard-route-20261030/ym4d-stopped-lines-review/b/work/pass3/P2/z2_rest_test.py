# Exact small case for candidate 21: 2+1 dimensional Z_2 lattice gauge theory on a spatial 3x3 torus,
# trivial electric flux = spin-flip even sector of the dual Ising transfer matrix on 3x3 sites (512 states).
# Symmetries at rest: translations (9), point group D4 (8, non-abelian, one 2-dimensional irrep E).
# Check  sum_{j<=k}(1-w^S_j) <= 2 d sum_{i<=k d}(1-w_{rho,i})  for P^t, w = lambda/lambda_0,
# with w^S the list invariant under translations, spin flip and D4, and rho an irrep of D4 at rest.
import numpy as np, itertools
L=3; N=L*L; M=1<<N
s=1-2*((np.arange(M)[:,None]>>np.arange(N))&1)          # spins +-1
site=lambda x,y:(x%L)+L*(y%L)
bond=np.zeros(M)
for x in range(L):
    for y in range(L):
        bond+=s[:,site(x,y)]*s[:,site(x+1,y)]+s[:,site(x,y)]*s[:,site(x,y+1)]
def perm_op(f):
    # permutation of configurations induced by the site map f
    p=np.zeros(M,dtype=int)
    for x in range(L):
        for y in range(L):
            a,b=f(x,y); p|=((np.arange(M)>>site(x,y))&1)<<site(a,b)
    return p
Tr=[perm_op(lambda x,y,a=a,b=b:(x+a,y+b)) for a in range(L) for b in range(L)]
rot=[((1,0),(0,1)),((0,-1),(1,0)),((-1,0),(0,-1)),((0,1),(-1,0))]
ref=[((1,0),(0,-1)),((-1,0),(0,1)),((0,1),(1,0)),((0,-1),(-1,0))]
D4=rot+ref
ops=[perm_op(lambda x,y,m=m:(m[0][0]*x+m[0][1]*y,m[1][0]*x+m[1][1]*y)) for m in D4]
char={'A1':[1]*8,'A2':[1,1,1,1,-1,-1,-1,-1],'B1':[1,-1,1,-1,1,1,-1,-1],'B2':[1,-1,1,-1,-1,-1,1,1],'E':[2,0,-2,0,0,0,0,0]}
dim={'A1':1,'A2':1,'B1':1,'B2':1,'E':2}
flip=(M-1)-np.arange(M)
def avg(perms,coef=None):
    A=np.zeros((M,M)); c=coef or [1.0]*len(perms)
    for p,cc in zip(perms,c): A[p,np.arange(M)]+=cc/len(perms)
    return A
P0=avg(Tr)@avg([np.arange(M),flip])
basis={}
for r in char:
    Q=P0@avg(ops,char[r])*dim[r]; Q=(Q+Q.T)/2
    e,U=np.linalg.eigh(Q); basis[r]=U[:,e>0.5]
print('dimensions at rest, even:',{r:basis[r].shape[1] for r in basis})
ham=np.array([bin(i).count('1') for i in range(M)])
X=np.arange(M)[:,None]^np.arange(M)[None,:]
worst=0
for Ks in [0.05,0.2,0.33,0.44,0.7,1.2]:
    for Kt in [0.2,0.6,1.0,1.6,2.5]:
        T=np.exp(Ks*bond/2)[:,None]*np.exp(Kt*(N-2*ham[X]))*np.exp(Ks*bond/2)[None,:]
        l0=np.linalg.eigvalsh(basis['A1'].T@T@basis['A1'])[-1]
        w={r:np.clip(np.sort(np.linalg.eigvalsh(basis[r].T@T@basis[r]))[::-1][::dim[r]]/l0,0,1) for r in basis}
        for t in [1,2,4,16,64]:
            S=1-w['A1']**t; line=[]
            for r in ['A2','B1','B2','E']:
                d=dim[r]; W=1-w[r]**t
                for k in range(1,len(S)+1):
                    h=k*d; rhs=2*d*(W[:h].sum()+max(0,h-len(W))); lhs=S[:k].sum()
                    if rhs>1e-13: worst=max(worst,lhs/rhs)
        print('Ks',Ks,'Kt',Kt,'gaps -log w: second A1 %.4f'%(-np.log(max(w['A1'][1],1e-300))),
              {r:round(float(-np.log(max(w[r][0],1e-300))),4) for r in ['A2','B1','B2','E'] if len(w[r])})
print('largest ratio lhs/rhs over all couplings, times, irreps, k: %.4f (the lemma says <= 1)'%worst)
