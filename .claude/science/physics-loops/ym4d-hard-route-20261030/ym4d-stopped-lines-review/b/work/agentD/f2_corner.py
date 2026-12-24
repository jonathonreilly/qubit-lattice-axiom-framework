# F2: folded top eigenvalue when only the corner box [0,2]^4 is near flat, rest Haar; threshold 5.364 at beta=1.
import os,sys,math
for o in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[o]="1"
sys.path.insert(0,sys.argv[1])
import numpy as np
from fold import build,operator,haar,CONJ
from scipy.sparse.linalg import eigsh
sel,comp,faces=build(6)
rng=np.random.default_rng(5)
def nearid(n,ang):
    # uniform Haar in ball of angle ang
    out=[]
    while len(out)<n:
        t=ang*rng.random()**(1/3); v=rng.normal(size=3); v/=np.linalg.norm(v)
        out.append([math.cos(t),*(math.sin(t)*v)])
    return np.array(out)
def inbox(key,m):
    s,a=key; return all(x<=m for x in s) and s[a]+1<=m
def I(n,x): return sum((x/2)**(n+2*k)/(math.factorial(k)*math.factorial(k+n)) for k in range(60))
M=lambda t: 2*I(1,t)/t
D=lambda b: 2*math.log(M(3*b))-35/12*math.log(M(72*b/35))
print("1/r+5r at 1:",I(1,1.)/I(2,1.)+5*I(2,1.)/I(1,1.)," price 1296 D(1) =",1296*D(1.)," +log(81e) =",1296*D(1.)+math.log(81*math.e))
flat=np.tile([1.,0,0,0],(len(comp),1))
print("flat tile top",eigsh(operator(sel,comp,faces,flat),k=1,which='LA',return_eigenvectors=False))
for m,ang in ((2,0.02),(2,1/7),(3,0.35),(3,0.25)):
    idx=[i for k,i in comp.items() if inbox(k,m)]
    Q=haar(len(comp),rng); Q[idx]=nearid(len(idx),ang)
    top=eigsh(operator(sel,comp,faces,Q),k=1,which='LA',return_eigenvectors=False)[0]
    p=(2*ang-math.sin(2*ang))/(2*math.pi); verts=(m+1)**4
    ch=len(idx)-verts+2
    print("box",m,"angle",round(ang,3),"links",len(idx),"chords",ch,"cost",round(-ch*math.log(p),1),"top",round(top,4))
