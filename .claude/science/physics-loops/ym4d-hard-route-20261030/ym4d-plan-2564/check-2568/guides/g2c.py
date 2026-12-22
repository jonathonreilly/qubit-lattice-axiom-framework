# G2 (b) again: all eigenvalues of Lt up to 1.6 by a dense solve in parity sectors, two cutoffs, k<=8.
import math, sys, numpy as np, scipy.sparse as sp
law=lambda k,b: k+k*k/(b*math.log(2+k/b)**2)
def twoa(beta,ks,M):
    n=np.arange(-M,M+1); N=len(n); I=sp.identity(N); S=sp.diags([1.0],[1],shape=(N,N))
    c=lambda a,b: sp.kron(S if a==1 else (S.T if a==-1 else I), S if b==1 else (S.T if b==-1 else I))
    cos=lambda a,b: .5*(c(a,b)+c(-a,-b)); isin=lambda a,b: .5*(c(a,b)-c(-a,-b))   # i*sin
    c1,c2,c12=cos(1,0),cos(0,1),cos(-1,1); s1,s2,s12=isin(1,0),isin(0,1),isin(-1,1)
    g1=beta*(s1-s12); g2=beta*(s2+s12); n2=sp.diags(n.astype(float)**2)
    H=(sp.kron(n2,I)+sp.kron(I,n2)-.25*(g1@g1+g2@g2))/beta-.5*(c1+c2+2*c12)
    L=sp.bmat([[H+c1+c12,-c12],[-c12,H+c2+c12]]).tocsr(); HH=sp.block_diag([H,H]).tocsr()
    R=sp.kron(sp.identity(2),sp.csr_matrix(np.eye(N*N)[::-1])) if False else None
    # parity (t1,t2)->(-t1,-t2) reverses the index inside each component; even and odd sectors
    size=N*N; half=size//2; ev=[]; vec=[]
    for sg in (1,-1):
        cols=[];rows=[];val=[];q=0
        for comp in range(2):
            for i in range(half): cols+=[q,q]; rows+=[comp*size+i,comp*size+size-1-i]; val+=[2**-.5,sg*2**-.5]; q+=1
            if sg==1: cols.append(q); rows.append(comp*size+half); val.append(1.); q+=1
        T=sp.csr_matrix((val,(rows,cols)),shape=(2*size,q)); e,Z=np.linalg.eigh((T.T@L@T).toarray())
        k=e<=1.6; ev+=list(e[k]); vec.append(T@Z[:,k])
    ev=np.array(ev); Z=np.hstack(vec)[:,ev<=1]; out={}; cur=Z
    for k in range(1,max(ks)+1):
        cur=HH@cur
        if k in ks: out[k]=np.linalg.svd(cur,compute_uv=False)[0]**(1/k)/law(k,beta)
    return np.sort(ev),out
beta=float(sys.argv[1])
for M in (int(sys.argv[2]),int(sys.argv[3])):
    ev,o=twoa(beta,[1,2,4,8],M); print('beta %g cutoff %d eigenvalues<=1.6: %s | quotients %s'%(beta,M,' '.join('%.4f'%x for x in ev),' '.join('k=%d:%.3f'%t for t in o.items())))
