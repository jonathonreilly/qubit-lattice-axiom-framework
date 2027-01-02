"""Numerical search only. PSD variables at fixed radial energy E for T(-e)T(e).
No proof dependence on this file. Project the O(4) amplitudes to a small
real coordinate list with independent diagonal and first-rotation parts."""
import numpy as np
from functools import lru_cache
from itertools import product
def rot(i,j):
    r=np.zeros((4,4));r[j,i]=1;r[i,j]=-1
    return r
def tlabels():
    out=[np.diag([3,-1,-1,-1])/np.sqrt(12)]
    def off(i,j):
        r=np.zeros((4,4));r[j,i]=r[i,j]=1/np.sqrt(2);return r
    out.extend(off(0,j) for j in [1,2,3])
    out.extend([np.diag([0,1,-1,0])/np.sqrt(2),np.diag([0,1,1,-2])/np.sqrt(6)])
    out.extend(off(i,j) for i,j in [(1,2),(1,3),(2,3)])
    return np.array(out)
ts=tlabels()
def reps(rot):
    return np.einsum('aij,bij->ab',ts,rot@ts-ts@rot)
I=np.eye(9)
def total(r):return np.kron(r,I)+np.kron(I,r)
def dif(r):return np.kron(r,I)-np.kron(I,r)
Jx,Jy,Jz=[total(reps(rot(i,j))) for i,j in [(2,3),(3,1),(1,2)]]
D=np.array([total(reps(rot(0,i))) for i in (1,2,3)])
S=np.array([2*dif(reps(rot(0,i))) for i in (1,2,3)])
sgn=np.array([1,-1,-1,-1,1,1,1,1,1],float)
par=np.kron(sgn,sgn)
swap=np.eye(81).reshape(9,9,9,9).transpose(1,0,2,3).reshape(81,81)
cas=-(Jx@Jx+Jy@Jy+Jz@Jz)
emb={}
for p,o in product([1,-1],repeat=2):
    mm=(np.eye(81)+p*swap)/2 * ((1+o*par)/2)[None,:]
    vals,V=np.linalg.eigh(cas - 50*Jz@Jz +300*(np.eye(81)-mm))
    for j in range(5):
        for v in V[:,abs(vals-j*(j+1))<1e-5].T:
            Z=np.zeros((81,2*j+1),complex); Z[:,j]=v
            for m in range(1,j+1):
                Z[:,j+m]=(1j*Jx-Jy)@Z[:,j+m-1]/np.sqrt((j+m)*(j-m+1))
                Z[:,j-m]=(-1)**m*Z[:,j+m].conjugate()
            assert np.max(abs(Z.conj().T@Z-np.eye(2*j+1)))<1.e-8
            assert np.max(abs(1j*Jz@Z-Z*np.arange(-j,j+1)))<1.e-8
            emb[(p,j,o,len(emb))]=Z
assert sum(Z.shape[1] for Z in emb.values())==81
def mn(a,b):
    p,j,o,_=a; p1,k,r,_=b
    assert p==p1
    va,vb=emb[a],emb[b]
    if j==k and o==r:
        u=va@vb.conj().T
        assert np.max(abs(u.imag))<1e-8
        return 'M',u.real
    if o!=r and abs(j-k)<=1 and j+k>=1:
        m=np.arange(-min(j,k),min(j,k)+1)
        if j==k:fact=m/(j*(j+1))
        else:
            l=max(j,k);fact=np.sqrt((l*l-m*m)/(l*l*(4*l*l-1)))
        z=(va[:,j+m]*fact)@vb[:,k+m].conj().T
        z*= -1j*1j**(k-j)
        assert np.max(abs(z.imag))<1e-8
        return 'Z',z.real
    return None,None
weights=[];Mm=[];Nz=[]
vv=np.diag(sgn).ravel()
Mm.append(np.outer(vv,vv))
Nz.append(np.zeros((81,81)))
alltags={}
for p in (1,-1):
    tags=alltags[p]=sorted(k for k in emb if k[0]==p)
    for ia,a in enumerate(tags):
        for ib in range(ia,len(tags)):
            b=tags[ib];kind,x=mn(a,b)
            if kind is None:continue
            weights.append((len(Mm),p,ia,ib,kind,a[1],b[1]))
            if kind=='M':
                Mm.append(x+(x.T if ia!=ib else 0));Nz.append(np.zeros_like(x))
            else:
                Mm.append(np.zeros_like(x)); Nz.append(x-x.T)
M=np.array(Mm);Z=np.array(Nz);del Mm,Nz
rotmom=np.array([Jy@Z-Z@Jy,Z@Jx-Jx@Z,Z])
# Each row is either the vacuum or the multiplier of a scalar PSD entry.
def reduction(t,delta):
    # j+k=t, j-k=delta.
    p=(-1)**int(t-delta)
    tags=alltags[p]; keep=[a for a,tag in enumerate(tags) if delta<=tag[1]<=t]
    if not keep:return None
    mat=np.zeros((len(tags),len(tags),len(M)))
    for i,s,a,b,kind,j,k in weights:
        if p!=s or a not in keep or b not in keep:continue
        if kind=='M':f=1
        elif j==k:f=delta*(t+1)
        else:
            l=max(j,k)
            f=np.sqrt((l*l-delta*delta)*((t+1)**2-l*l))
        mat[a,b,i]=mat[b,a,i]=f*(1. if a==b else .5)
    return mat[keep][:,keep]

# Equation: at each level, d(A)+P(A)=0, where e is on the right.
comp=np.stack([np.kron(I,ts[:,mu,:]) for mu in range(4)])
def divmat(M,Z,degree=1):
    # M batch x 81 x 81, Z vector x batch x 81 x 81
    out=np.zeros((degree+1,len(M),81,36))
    out[1]=M@comp[0];out[0]=-8*out[1]
    for k in range(3):
        out[0]+=(Z[k]-M@D[k])@comp[k+1]
    return out
def flip(T):
    x=T.reshape(-1,9,9,9,9)
    return (x.transpose(0,2,4,1,3)*sgn[None,None,:,None,None]*sgn[None,None,None,:,None]).reshape(-1,81,81)
# Want G_ad,bc -> s_d s_b G_ba,cd ; G_i j,k l -> s_j s_k G_k i,l j.
# permute old axes (k,i,l,j) into (i,j,k,l).
assert np.max(abs(flip(M[:1])[0]-np.eye(81)))<1e-9
assert np.max(abs(flip(flip(M))-M))<1.e-9
assert np.max(abs(divmat(M,rotmom)[0,0]))<1.e-9
if __name__=='__main__':
    print('spin multiplicities')
    for p in [1,-1]:print(p,[tag[1:3] for tag in alltags[p]])
    print('primitive rows',len(M),'independent M',np.linalg.matrix_rank(M.reshape(len(M),-1)))
    print('ranks',*[np.linalg.matrix_rank((M+s*flip(M)).reshape(len(M),-1)) for s in (-1,1)])
    print('div0',np.max(abs(divmat(M,rotmom)[0,0])))
