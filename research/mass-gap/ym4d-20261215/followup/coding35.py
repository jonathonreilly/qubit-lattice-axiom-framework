"""QC35. Exact finite protocols up to floating matrix arithmetic, not lattice samples."""
import itertools, numpy as np
from math import log

def tensor(factors):
    out = np.ones((1,1))
    for x in factors:
        out = np.kron(out,x)
    return out

def embed(A,j,n):
    return tensor([A if k==j else np.eye(2) for k in range(n)])

def entropy(a):
    a = np.asarray(a)
    a = a[a>1e-14]
    return -(a*np.log(a)).sum()

def comm(A,B):
    return np.linalg.norm(A@B-B@A,ord=2)

def check(N,shared):
    p, t, E, angle, eps = .047, 2.0, .42, .44, .013
    modes = 1 if shared else N
    H = sum(embed(np.diag([0.,E]),i,modes) for i in range(modes))
    omega = np.eye(len(H))[:,0]
    B = [embed(np.array([[0.,0.],[1.,0.]]),0 if shared else i,modes) for i in range(N)]
    U = [np.cos(angle)*np.eye(len(H))+1j*np.sin(angle)*(b+b.T) for b in B]
    Q = [b@np.linalg.solve(b.T@b+eps*np.eye(len(H)),b.T) for b in B]
    K = [u.conj().T@H@u-H for u in U]
    energy_budget=0.
    pred = np.zeros((N,2))
    dmax=0.
    for i in range(N):
        g = sum(comm(K[i],U[j]) for j in range(i))
        energy_budget+=p*(K[i][0,0].real+p*g)
        d = sum(comm(Q[i],U[j]) for j in range(i+1,N))
        d += sum(max(comm(U[i].conj().T@Q[i]@U[i],U[j]),comm(Q[i],U[j])) for j in range(i))
        pred[i] = (Q[i][0,0],(U[i].conj().T@Q[i]@U[i])[0,0].real)
        dmax=max(dmax,d)
    W=[]
    joint=np.zeros((N,2,2))
    for x in itertools.product((0,1),repeat=N):
        prob=p**sum(x)*(1-p)**(N-sum(x))
        v=omega.copy()
        for i in range(N):
            if x[i]:
                v=U[i]@v
        W.append(v*np.sqrt(prob))
        for i in range(N):
            a = np.vdot(v,Q[i]@v).real
            joint[i,x[i]]+=prob*np.array([1-a,a])
    W=np.column_stack(W)
    rho=W@W.conj().T
    en=np.trace(H@rho).real
    assert en<=energy_budget+1e-10
    info=sum(entropy(x.sum(axis=0))+entropy(x.sum(axis=1))-entropy(x) for x in joint)
    S=entropy(np.linalg.eigvalsh(rho))
    root=np.diag(np.exp(-t*np.diag(H)/2))
    central=2*log(np.linalg.svd(root@W,compute_uv=False).sum())
    Z=log(np.trace(root@root))
    assert info<=S+1e-10 and S-t*en<=central+1e-10 and central<=Z+1e-10
    observed=joint[:,:,1]/np.array([1-p,p])
    err=np.max(abs(observed-pred))
    assert err<=p*dmax+1e-10
    if shared:
        assert err>.001 and dmax>0
        assert abs(en-p*sum(x[0,0].real for x in K))>1e-4
    else:
        assert err<1e-12 and abs(en-energy_budget)<1e-10
        assert abs(central-N*2*log(np.linalg.svd(
          np.diag([1.,np.exp(-t*E/2)])@np.array([
            [np.sqrt(1-p),np.sqrt(p)*np.cos(angle)],[0.,1j*np.sqrt(p)*np.sin(angle)]]),
          compute_uv=False).sum()))<1e-10
    print('shared' if shared else 'local', 'information entropy compressed log-heat total log-heat response-error',
          *(round(float(x),7) for x in (info,S,central,Z,err)))

check(4,False)
check(4,True)
