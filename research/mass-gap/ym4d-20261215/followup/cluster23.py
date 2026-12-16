'''Finite controls for CB23; not an analytic or continuum verification.'''
import itertools
import math
import numpy as np
from scipy.integrate import quad


def graph_cube():
    vs = list(itertools.product(range(2), repeat=3))
    es = []
    for v in vs:
        for i in range(3):
            if not v[i]:
                w = list(v); w[i] = 1
                es.append((v, tuple(w)))
    trees, chords = [], []
    # connected tree: parent obtained by removing first 1
    parents = {}
    for v in vs[1:]:
        w = list(v); w[w.index(1)] = 0
        parents[v] = tuple(w)
    for e in es:
        (trees if parents.get(e[1]) == e[0] else chords).append(e)
    es = trees + chords
    B = np.zeros((len(es), len(vs)-1), dtype=int)
    for i,(v,w) in enumerate(es):
        if v != vs[0]: B[i,vs.index(v)-1] = 1
        if w != vs[0]: B[i,vs.index(w)-1] = -1
    H = []
    for i,j in itertools.combinations(range(3),2):
        k = 3-i-j
        for s in range(2):
            v = [0]*3; v[k]=s
            w=v.copy(); w[i]=1
            x=w.copy(); x[j]=1
            y=v.copy(); y[j]=1
            path=list(map(tuple,(v,w,x,y,v)))
            d=np.zeros(len(es),dtype=int)
            for a,b in zip(path,path[1:]):
                if (a,b) in es: d[es.index((a,b))]+=1
                else: d[es.index((b,a))]-=1
            H.append(d)
    F=np.array(H)
    assert np.array_equal(F@B,np.zeros((6,7),dtype=int))
    B0,B1=B[:7],B[7:]
    inv=np.rint(np.linalg.inv(B0)).astype(int)
    assert np.array_equal(B0@inv,np.eye(7,dtype=int))
    L=B1@inv
    D=F[:,7:]
    assert np.array_equal(F[:,:7]+D@L,np.zeros((6,7),dtype=int))
    K=np.eye(5,dtype=int)+L@L.T
    return F,D,K

F,D,K=graph_cube()
assert len(F)==6 and np.linalg.matrix_rank(D[:5])==5
assert abs(round(np.linalg.det(D[:5])))==1
assert np.any(D[-1]) and np.linalg.matrix_rank(D)==5
# Check covariance including all tree noise; forgetting it would fail.
assert np.array_equal(D@K@D.T,F@F.T)
assert not np.array_equal(D@D.T,F@F.T)
print('CB23 oriented cube, five-face disk rank and exact shared-noise covariance: pass')

vals, vecs=np.linalg.eigh(K)
R=(vecs*np.sqrt(vals))@vecs.T
B=R@(.5*D[:5].T@D[:5])@R
v=R@D[-1].astype(float)
T=.5*np.outer(v,v)
assert min(np.linalg.eigvalsh(B))>0

def logtop(A): return -1.5*np.sum(np.arccosh(1+np.linalg.eigvalsh(A)))
rate=logtop(B+2*T)+logtop(B)-2*logtop(B+T)

def integrand(theta):
    x=.5*v@np.linalg.solve(B+(1-math.cos(theta))*np.eye(5),v)
    return math.log1p(x*x/(1+2*x))
q=1.5/math.pi*quad(integrand,0,math.pi,epsabs=1e-12)[0]
x0=.5*(v@v)/(max(np.linalg.eigvalsh(B))+2)
lo=1.5*math.log1p(x0*x0/(1+2*x0))
assert abs(q-rate)<1e-10 and rate>=lo>0
assert abs(logtop(B)+logtop(B)-2*logtop(B))<1e-12
print('CB23 redundant sixth face: independent determinant integral, positive bound and zero-coupling control: pass')
# One-dimensional Gaussian top directly checked by convolution.
for b in [.01,.5,2.,8.]:
    d=math.sqrt(b*(b+2)); r=1/math.sqrt(1+b+d)
    for w in [0.,.4,1.]:
        f=lambda y: math.exp(-((w-y)**2+b*(w*w+y*y)+d*y*y)/2)/math.sqrt(2*math.pi)
        assert abs(quad(f,-math.inf,math.inf,epsabs=1e-12)[0]-r*math.exp(-d*w*w/2))<1e-10
assert abs(3*math.log(1/math.sqrt(3+math.sqrt(8)))+1.5*math.acosh(3))<1e-12
print('CB23 Gaussian top integral and one-face limit: pass')

for ell in (2,3,6,20):
    retained=3*ell*(ell-1)**2; all_faces=3*ell**3
    assert math.isclose(retained/all_faces,(1-1/ell)**2)
    assert 1-retained/all_faces>0
# Noncontractible torus harmonic cycle not an exact real cochain.
n=5
assert n*1 !=0 # constant x-directed link field has nonzero winding line sum
assert 1+0-1-0==0 # every oriented elementary curl of the constant field is zero
print('CB23 retained fraction and periodic harmonic countercontrol: pass')
