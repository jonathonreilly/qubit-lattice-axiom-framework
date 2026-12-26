# T4: own computation of the seam cell (one face a=1, four caps a=5), weight = prod d_n r_n^a * N^2.
import numpy as np, itertools
from math import log,exp
def bes(n,x):
    t=(x/2)**n
    for k in range(1,n+1): t/=k
    s=0.0
    for m in range(80):
        s+=t; t*=(x/2)**2/((m+1)*(m+1+n))
    return s
def cell(beta,nc=9,nf=16):
    r=lambda n: bes(n+1,beta)/bes(1,beta)
    M=nf+4*nc+2
    def step(v,lab):         # v[k] multiplicities of spin k (twice j); tensor with lab
        out=np.zeros(M)
        for k in np.nonzero(v)[0]:
            for q in range(abs(k-lab),k+lab+1,2):
                if q<M: out[q]+=v[k]
        return out
    areas=(1,5,5,5,5)
    Z={}
    # by symmetry the caps are interchangeable: need Z for (face in/out, number of caps)
    for face in (0,1):
        for caps in range(5):
            tot=0.0
            for labs in itertools.combinations_with_replacement(range(nc),caps):
                v=np.zeros(M); v[0]=1
                w=1.0
                for l in labs: v=step(v,l); w*=(l+1)*r(l)**5
                # multiplicity of the ordered assignments
                cnt=1
                from math import factorial
                cnt=factorial(caps)
                for l in set(labs): cnt//=factorial(labs.count(l))
                if face:
                    for k in range(min(nf,M)): tot+=cnt*w*(k+1)*r(k)*v[k]**2
                else: tot+=cnt*w*v[0]**2
            Z[(face,caps)]=tot
    return Z
for beta in (0.7,1.0,1.85,2.5,3,4,6):
    Z=cell(beta)
    best=[]
    # i = face or cap, j = face or cap
    for f in (0,1):
        for c in range(5):
            J=(f,c)
            # i = cap, j = cap
            def rho(J,i):   # density of i in J
                a=(J[0]-1,J[1]) if i=='f' else (J[0],J[1]-1)
                return 1-Z[a]/Z[J]
            for i in 'fc':
                if (i=='f' and f==0) or (i=='c' and c==0): continue
                for j in 'fc':
                    K=(f+1,c) if j=='f' else (f,c+1)
                    if K not in Z: continue
                    a,b=rho(J,i),rho(K,i)
                    if a>1e-15: best.append((b/a-1,b-a,J,i,j,a))
                    elif b<-1e-15: print("falls",J,i,j,a,b)
    m1=min(best,key=lambda t:t[0]); m2=min(best,key=lambda t:t[1])
    print("beta=%.2f  smallest relative gain of the density %.3e at J(face,caps)=%s i=%s j=%s (density %.3e) | smallest absolute gain %.3e at %s %s %s"%(beta,m1[0],m1[2],m1[3],m1[4],m1[5],m2[1],m2[2],m2[3],m2[4]))
