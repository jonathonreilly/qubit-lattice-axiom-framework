# Referee 2: independent Hessian of the SU(2) Wilson action at the four twist eaters, by analytic second derivatives with 2x2 matrices.
# U_l -> V_l exp(X_l),  X_l = i theta_l . sigma / 2.   S = sum_p (1 - (1/2) sigma_p tr U_p).
import numpy as np, itertools, math, sys
s1=np.array([[0,1],[1,0]],complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.diag([1,-1]).astype(complex); I2=np.eye(2,dtype=complex)
T=[0.5j*s1,0.5j*s2,0.5j*s3]
class Lat:
    def __init__(s,dims,twists):
        s.dims=dims; s.sites=list(itertools.product(*[range(d) for d in dims])); s.ix={v:i for i,v in enumerate(s.sites)}; s.N=len(s.sites)
        s.pl=[]
        for v in s.sites:
            for m,r in itertools.combinations(range(4),2):
                a=list(v);a[m]=(a[m]+1)%dims[m]; b=list(v);b[r]=(b[r]+1)%dims[r]
                sg=-1. if ((m,r) in twists and v[m]==0 and v[r]==0) else 1.
                s.pl.append(((4*s.ix[v]+m,+1),(4*s.ix[tuple(a)]+r,+1),(4*s.ix[tuple(b)]+m,-1),(4*s.ix[v]+r,-1),sg))
def eater(lat,a,b):
    U=np.array([I2]*(4*lat.N))
    for v in lat.sites:
        i=4*lat.ix[v]
        if v[0]==0: U[i]=1j*s1
        if v[1]==0: U[i+1]=1j*s2
        if v[2]==0: U[i+2]=a*I2
        if v[3]==0: U[i+3]=b*I2
    return U
def hess(lat,U):
    N=12*lat.N; H=np.zeros((N,N)); g=np.zeros(N); S=0.
    for p in lat.pl:
        sg=p[4]; ls=p[:4]
        # factors: for sign +: V exp(X): matrix V then insertion after V.  sign -: exp(-X) V^-1: insertion (with minus) before V^-1
        # write U_p = prod of [pre_j, slot_j, post_j]
        pre=[];post=[]
        for (l,e) in ls:
            V=U[l]
            if e>0: pre.append(V); post.append(I2)
            else: pre.append(I2); post.append(V.conj().T)
        def tr(ins):  # ins: dict slot-> matrix
            M=I2
            for j in range(4): M=M@pre[j]@ins.get(j,I2)@post[j]
            return np.trace(M).real
        S+=1-0.5*sg*tr({})
        for j in range(4):
            for a in range(3):
                g[3*ls[j][0]+a]+=-0.5*sg*ls[j][1]*tr({j:T[a]})
        for j in range(4):
            for k in range(4):
                for a in range(3):
                    for b in range(3):
                        if j==k: val=tr({j:(T[a]@T[b]+T[b]@T[a])/2})
                        else: val=tr({j:T[a]*ls[j][1],k:T[b]*ls[k][1]})
                        H[3*ls[j][0]+a,3*ls[k][0]+b]+=-0.5*sg*val
    return S,g,H
def gaugeD0(lat,U):
    # derivative of the orbit: X_l = Ad(V^-1) h(x) - h(x+mu)  (up to sign);  returns D0 as (12N)x(3N)
    D=np.zeros((12*lat.N,3*lat.N))
    for v in lat.sites:
        for m in range(4):
            w=list(v); w[m]=(w[m]+1)%lat.dims[m]; l=4*lat.ix[v]+m; V=U[l]
            for a in range(3):
                M=V.conj().T@T[a]@V
                for b in range(3): D[3*l+b,3*lat.ix[v]+a]+=(-2*np.trace(M@T[b])).real
                D[3*l+a,3*lat.ix[tuple(w)]+a]-=1
    return D
def pred(n,x,y):
    out=[]
    for a1,a2 in ((0,1),(1,0),(1,1)):
        for k1 in range(n):
            for k2 in range(n):
                for k3 in range(x):
                    for k4 in range(y):
                        out.append(4*math.sin(math.pi*(2*k1+a1)/(2*n))**2+4*math.sin(math.pi*(2*k2+a2)/(2*n))**2+4*math.sin(math.pi*k3/x)**2+4*math.sin(math.pi*k4/y)**2)
    return np.array(out)
boxes=[(2,3,3),(2,3,4)]+([(3,3,3)] if len(sys.argv)>1 else [])
for n,x,y in boxes:
    lat=Lat((n,n,x,y),{(0,1)}); dl=pred(n,x,y)
    for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)) if n==2 and y==3 else ((1,-1),):
        U=eater(lat,a,b); S,g,H=hess(lat,U); ev=np.linalg.eigvalsh(H); D0=gaugeD0(lat,U)
        nz=int((abs(ev)<1e-9).sum()); want=np.sort(np.concatenate([np.zeros(3*lat.N),np.repeat(dl/4,3)]))
        G=np.linalg.eigvalsh(D0.T@D0)
        print("n=%d (x,y)=(%d,%d) (a,b)=(%+d,%+d): S=%.1e |grad|=%.1e zero modes %d (3|L|=%d) max|ev-pred|=%.1e |H D0|=%.1e  spec(D0*D0)-Delta: %.1e  logdet' H: %.8f vs 3 logdet(Delta)-9|L|log4: %.8f"%(
            n,x,y,a,b,S,abs(g).max(),nz,3*lat.N,abs(ev-want).max(),abs(H@D0).max(),abs(np.sort(G)-np.sort(dl)).max(),np.log(ev[ev>1e-9]).sum(),3*np.log(dl).sum()-9*lat.N*math.log(4)))
