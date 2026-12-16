"""Self-tests for P33, finite identities only. Run with python3 period33.py."""
from itertools import product
import numpy as np

rng = np.random.default_rng(411)

def checked(a, b, tol=2e-10):
    assert np.max(np.abs(a-b)) < tol, np.max(np.abs(a-b))

def plus(x, j):
    return tuple(v+(i == j) for i, v in enumerate(x))

def box(shape):
    vertices = list(product(*map(range,shape)))
    edges = [(x,j) for x in vertices for j in range(3) if x[j]+1<shape[j]]
    faces = [(x,i,j) for x,i in edges for j in range(i+1,3) if x[j]+1<shape[j]]
    n, m = len(vertices), len(edges)
    grad, curl = np.zeros((m,n)), np.zeros((len(faces),m))
    for k,(x,j) in enumerate(edges):
        grad[k,vertices.index(plus(x,j))] = 1
        grad[k,vertices.index(x)] = -1
    for k,(x,i,j) in enumerate(faces):
        for e,sign in (((x,i),1),((plus(x,i),j),1),((plus(x,j),i),-1),((x,j),-1)):
            curl[k,edges.index(e)] = sign
    def path(x):
        p, z = np.zeros(m), (0,0,0)
        for j,width in enumerate(x):
            for _ in range(width):
                p[edges.index((z,j))] += 1
                z = plus(z,j)
        return p
    cycles, filling, pivots = [], [], []
    for k,(x,i) in enumerate(edges):
        row = path(x)-path(plus(x,i))
        row[k] += 1
        if not np.any(row):
            continue
        w = np.zeros(len(faces))
        for j in range(i+1,3):
            for s in range(x[j]):
                z = x[:j]+(s,)+(0,)*(2-j)
                w[faces.index((z,i,j))] -= 1
        cycles.append(row)
        filling.append(w)
        pivots.append(k)
    C, J = np.array(cycles), np.array(filling)
    checked(C,J@curl)
    checked(C@grad,np.zeros((len(C),n)))
    checked(C[:,pivots],np.eye(len(C)))
    perturbed = J.copy()
    perturbed[1,np.flatnonzero(J[1])[0]] *= -1
    assert np.max(abs(perturbed@curl-C)) > 1
    y = np.zeros(m)
    y[pivots] = rng.normal(size=len(C))
    a = y - grad@np.linalg.lstsq(grad,y,rcond=None)[0]
    checked(grad.T@a, np.zeros(n))
    checked(C@a,y[pivots])
    checked(curl@a,curl@y)
    # Hodge energy by explicit component differences and end values.
    energy = 0
    for k,(x,i) in enumerate(edges):
        for j in range(3):
            e = plus(x,j),i
            if e in edges:
                energy += (a[k]-a[edges.index(e)])**2
        energy += (int(x[i]==0)+int(x[i]+2==shape[i]))*a[k]**2
    checked(energy,np.linalg.norm(curl@a)**2)
    # Positive finite Green kernel, nonconstant common cutoff.
    U = rng.normal(size=(m,m))
    K = np.eye(m)+U@U.T/m
    G = np.linalg.inv(K)
    cutoff = np.diag(rng.random(size=m))
    H = C@G@cutoff
    S = C@G@C.T
    assert np.linalg.eigvalsh(cutoff@G@cutoff-H.T@np.linalg.solve(S,H))[0]>-1e-10
    w = rng.normal(size=m)
    B = curl@G@cutoff@w
    JB = np.zeros(m)
    JB[pivots] = J@B
    checked(curl@JB,B)
    # Changing one face's cutoff generally breaks exactness.
    B[0] += 1
    JB[pivots] = J@B
    assert np.linalg.norm(curl@JB-B) > .1
    print("cycle-Hodge identities", shape, len(C), "pivots")

def taper_test():
    # Side facet x0=-5 at physical time zero. Its extension can reach the slice.
    b = 256
    width = 1+min(b//2,b-2)
    value = lambda d,t: max(0,1-16*abs(t)/d)
    assert value(width,5)>0 and value(min(width,1),5)==0
    for d in range(1,2*b+1):
        t = np.arange(-d,d+1)
        v = np.maximum(0,1-16*abs(t)/d)
        w = np.maximum(0,1-16*abs(t)/(d+1))
        assert d*(np.sum(np.diff(v)**2)+np.sum((w-v)**2)) <= 35
    for n in (1024*128*b, 1024*128*b+2, 1024*128*b+2*b):
        k, r = divmod(n,b+20)
        assert b+(r+k-1)//k <= 2*b
    print("side wall taper rejects omitted internal seam")

def score_test():
    # Gaussian with both drift and asymmetric Stein coefficient.
    m = 7
    I = np.eye(m)
    U = rng.normal(size=(m,m))
    A = I+U@U.T/m
    L = rng.normal(size=(m,m))/7
    D = (I-L)@A-I
    assert np.linalg.norm(D-D.T)>.01
    for s in (.001,.1,1.0,5.0):
        a, q = np.exp(-s),np.sqrt(-np.expm1(-2*s))
        B = a*a*A+q*q*I
        inv = np.linalg.inv(B)
        # Conditional means of W and g given W_s.
        relative = a*L@(a*A@inv)+(a*a/q)*D@(q*inv)
        checked(relative,I-inv)
        assert np.linalg.norm(a*L@(a*A@inv)+(a*a/q)*D.T@(q*inv)-I+inv)>1e-7
        fisher = np.trace(relative@B@relative.T)
        checked(fisher, a*a*np.trace((I-inv)@(A-I)))
    print("drift plus nonsymmetric defect and entropy derivative")

def replica():
    A = rng.uniform(.1,2,(4,4))
    K = A@A.T
    K /= np.linalg.norm(K)
    C = K@K
    P = K*K
    W = np.empty((4,4,4,4))
    for i,j,k,l in np.ndindex(W.shape):
        W[i,j,k,l] = K[i,l]*K[k,j]/(K[i,j]*K[k,l])
    pair = np.einsum("ij,kl,ijkl->",P,P,2*W/(1+W*W))
    overlap = np.einsum("ij,kl,mn,ijkl,ijmn->",P,P,P,W,W)
    checked(pair,np.trace(C@C))
    checked(overlap,np.trace(C@C@C))
    assert overlap <= pair**1.5 + 1e-10 and abs(overlap-pair**2)>1e-6
    print("shared-circle overlap differs from iid product")

if __name__=="__main__":
    for dims in [(3,4,3),(4,4,4)]:
        box(dims)
    taper_test()
    score_test()
    replica()
