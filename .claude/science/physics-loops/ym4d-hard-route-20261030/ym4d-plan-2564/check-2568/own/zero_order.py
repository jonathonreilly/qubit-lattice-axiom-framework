# A.1, zero-order part of the same-row block (without 4/beta), SU(2) links on a 3^3 spatial torus, two temporal neighbours per link:
# matrix N_{(e,k),(f,i)} = X_{e,k}X_{f,i}V/beta - 2 delta_{ef} sum_l eps_{l i k} X_{e,l}V/beta.  Tests: symmetric part and own-link formula, norm <= 18.
import numpy as np, itertools
rng=np.random.default_rng(25682); L=3
def mul(p,q): return np.array([p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3],p[0]*q[1]+p[1]*q[0]+p[2]*q[3]-p[3]*q[2],p[0]*q[2]-p[1]*q[3]+p[2]*q[0]+p[3]*q[1],p[0]*q[3]+p[1]*q[2]-p[2]*q[1]+p[3]*q[0]])
cj=lambda q:q*np.array([1,-1,-1,-1]); E=np.eye(4)[1:]
eps=lambda i,j,k:(i-j)*(j-k)*(k-i)/2
sites=list(itertools.product(range(L),repeat=3)); lid={(x,m):n for n,(x,m) in enumerate(itertools.product(sites,range(3)))}; NL=len(lid)
sh=lambda x,m:tuple((x[i]+(i==m))%L for i in range(3))
plaq=[[(lid[x,m],0),(lid[sh(x,m),n],0),(lid[sh(x,n),m],1),(lid[x,n],1)] for x in sites for m in range(3) for n in range(m+1,3)]
def re(qs):
    r=np.array([1.,0,0,0])
    for q in qs: r=mul(r,q)
    return r[0]
def test(U,T):
    H=np.zeros((3*NL,3*NL)); G=np.zeros(3*NL); EU=[[mul(E[a],U[e]) for a in range(3)] for e in range(NL)]
    val=lambda q,o: cj(q) if o else q
    for p in plaq:
        base=[val(U[e],o) for e,o in p]
        for s,(e,o) in enumerate(p):
            for i in range(3):
                q=list(base); q[s]=val(EU[e][i],o); G[3*e+i]-=re(q)
                for k in range(3):                     # X_k X_i on the same link inserts E_i E_k U
                    q2=list(base); q2[s]=val(mul(E[i],mul(E[k],U[e])),o); H[3*e+k,3*e+i]-=re(q2)
                for s2,(f,o2) in enumerate(p):
                    if s2!=s:
                        for k in range(3): q3=list(q); q3[s2]=val(EU[f][k],o2); H[3*f+k,3*e+i]-=re(q3)
    S=np.zeros((NL,4))
    for e in range(NL):
        for t in range(2):
            for i in range(3):
                G[3*e+i]-=EU[e][i]@T[e,t]
                for k in range(3): H[3*e+k,3*e+i]-=mul(E[i],mul(E[k],U[e]))@T[e,t]
    N=H.copy(); err=0
    for e in range(NL):
        for k in range(3):
            for i in range(3): N[3*e+k,3*e+i]-=2*sum(eps(l,i,k)*G[3*e+l] for l in range(3))
        # own-link formula: (U.S) delta - eps_{ikl} g_l, with U.S = trace/3 of X_kX_kV/beta
        us=H[3*e,3*e]; F=np.array([[us*(k==i)-sum(eps(i,k,l)*G[3*e+l] for l in range(3)) for i in range(3)] for k in range(3)])
        err=max(err,abs(F-N[3*e:3*e+3,3*e:3*e+3]).max()); own=np.linalg.norm(F,2); assert own<=6+1e-9
    return np.linalg.norm(N,2),err
unit=lambda *s:(lambda a:a/np.linalg.norm(a,axis=-1,keepdims=True))(rng.normal(size=s+(4,)))
one=np.zeros((NL,4)); one[:,0]=1; T1=np.zeros((NL,2,4)); T1[...,0]=1
res={'vacuum':test(one,T1),'random':max(test(unit(NL),unit(NL,2)) for _ in range(6)),
     'random signs (centre elements)':max(test(one*rng.choice([-1,1],size=(NL,1)),T1*rng.choice([-1,1],size=(NL,2,1))) for _ in range(6)),
     'near vacuum':test((lambda a:a/np.linalg.norm(a,axis=1,keepdims=True))(one+.3*rng.normal(size=(NL,4))),T1)}
for k,(n,e) in res.items(): print('%-32s norm of zero-order block %.4f (bound 18)   own-link formula error %.1e'%(k,n,e))
print('all below 18:',all(n<=18 for n,_ in res.values()))
