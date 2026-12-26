# Second implementation of the leading term of (X4): no trace formula.  Gaussian law with precision beta*H on an
# even torus of side S, eight colours (direction, parity).  P_c acts on f=xi^T K xi/2 through the conditional mean
# map M_c = 1 - Q_c H/6.  grad L f = X xi, X=K-(1/8) sum_c M_c^T K M_c.  Integers in sparse matrices.
import numpy as np, scipy.sparse as sp, os, time
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
def build(S):
    n=S**4; idx=np.arange(n).reshape((S,)*4); I=sp.identity(n,format='csr',dtype=np.int64)
    sh=[sp.csr_matrix((np.ones(n,np.int64),(np.arange(n),np.roll(idx,-1,axis=m).ravel())),shape=(n,n)) for m in range(4)]
    rows=[]
    for a in range(4):
        for b in range(a+1,4):
            bl=[None]*4; bl[b]=sh[a]-I; bl[a]=-(sh[b]-I)
            for m in range(4):
                if bl[m] is None: bl[m]=sp.csr_matrix((n,n),dtype=np.int64)
            rows.append(sp.hstack(bl))
    d=sp.vstack(rows).tocsr(); H=(d.T@d).tocsr(); H.eliminate_zeros()
    par=(np.indices((S,)*4).sum(0)%2).ravel(); col=np.concatenate([2*m+par for m in range(4)])
    return H,col
for S in (8,10):
    t=time.time(); H,col=build(S); N=H.shape[0]; one=sp.identity(N,format='csr',dtype=np.int64)
    same=(H.multiply(sp.csr_matrix((np.ones(H.nnz),H.indices,H.indptr),shape=H.shape))).tocoo()
    offd=[(r!=c) and col[r]==col[c] for r,c in zip(same.row[:2000],same.col[:2000])]
    H2=(H@H).tocsr()
    # 6*M_c = 6 - Q_c H ; 36 * 8 X = 288 K - sum (6M_c)^T K (6M_c)
    def X288(K):
        out=288*K
        for c in range(8):
            Q=sp.diags((col==c).astype(np.int64)).tocsr(); M=(6*one-Q@H).tocsr(); out=out-(M.T@(K@M))
        return out.tocsr()
    XH=X288(H); XH2=X288(H2)
    tr=lambda A,B: int(A.multiply(B.T).sum())
    # f with K=H-eps H^2, K1=1-eps H :  D(eps)=48 Tr(K1 X)-Tr(K1 H K)
    c0=48*tr(one,XH)/288-tr(one,H2)
    c1=-48*(tr(H,XH)+tr(one,XH2))/288+2*tr(H,H2)
    c2=48*tr(H,XH2)/288-tr(H2,H2)
    print(f"side {S}: components {N}, colours never share a face: {not any(offd)}; per component: eps^0 {c0/N:.12f}, eps^1 {c1/N:.12f}, eps^2 {c2/N:.12f}  [{time.time()-t:.0f}s]",flush=True)
