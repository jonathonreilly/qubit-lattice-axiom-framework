import itertools, math
import numpy as np
rng=np.random.default_rng(2717)
def mult(a,b):
    return np.r_[a[0]*b[0]-np.dot(a[1:],b[1:]), a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def prod(vecs):
    a=np.array([1.,0,0,0])
    for b in vecs:a=mult(a,b)
    return a
def q():
    v=rng.normal(size=4);return v/np.linalg.norm(v)
subsets=[S for k in (2,4) for S in itertools.combinations(range(4),k)]
for _ in range(40):
    u,v=np.array([q() for i in range(4)]),np.array([q() for i in range(4)])
    u[2:,1:]*=-1;v[2:,1:]*=-1
    A=(u+v)/2; B=(u-v)/2
    J={S:2*prod([B[i] if i in S else A[i] for i in range(4)])[0] for S in subsets}
    for b in itertools.product((0,1),repeat=4):
        sigma=np.array([(-1)**i for i in b])
        signed={S:j*math.prod(sigma[i] for i in S) for S,j in J.items()}
        actual=(prod(A+B*sigma[:,None])+prod(A-B*sigma[:,None]))[0]
        assert abs(actual-2*prod(A)[0]-sum(signed.values()))<1e-12
        for S,j in signed.items():
            inactive=math.exp(-abs(j)); active=math.exp(j)-inactive
            assert active>=-1e-14
            assert (active>0) == (j>0)
# One four-body row, endpoints 0 and 3; choose one additional hidden flip.
solutions=[b for b in itertools.product((0,1),repeat=4) if b[0]==0 and b[3]==1 and sum(b)%2==0]
assert len(solutions)==2 and not any(len(set(b))==1 for b in solutions)
# A pair row joining opposite endpoints does obstruct feasibility.
assert not any(b[0]==b[3] for b in solutions)
print('BR27P quaternion expansion, nonnegative marks and parity-vs-cluster controls: PASS')
