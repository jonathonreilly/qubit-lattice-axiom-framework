# Test of the short argument in Note 7 (R01.md) on the four-cell {0,1,2}^4 of row 2432.
# Question: b * E sum_p |curl_p|^2 in the pinned Gibbs law, for
#   (F) the best extension that is fixed before the integration (least squares over all 8 interior link vectors),
#   (R) the extension that rotates with the interior gauge (forest link ((0,1,1,1),1)).
# Expected: (F) grows like b (check of row 2433, L72), (R) stays bounded.
# Unit quaternions; heat bath on the 8 interior links; many independent chains, vectorised.
import numpy as np, itertools, sys, time
rng=np.random.default_rng(20261223)
S=2; d=4
def qmul(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def qc(a): return a*np.array([1.,-1,-1,-1])
# Convention: U = x + i y.sigma.  (i y.sigma)(i z.sigma) = -(y.z) - i (y x z).sigma, so map to quaternions with the vector part -y.
def fromU(x,y): return np.concatenate([np.asarray(x)[...,None],-np.asarray(y)],-1)
def rot(U,v):          # R_U v, with U (i/2 v.sigma) U^+ = i/2 (R_U v).sigma ; the vector map v -> -v commutes with conjugation
    z=np.zeros(np.broadcast_shapes(U.shape[:-1],v.shape[:-1])+(1,))
    vv=np.concatenate([z,np.broadcast_to(v,z.shape[:-1]+(3,))],-1)
    return qmul(qmul(np.broadcast_to(U,vv.shape),vv),qc(np.broadcast_to(U,vv.shape)))[...,1:]
def expsig3(t): return fromU(np.array(np.cos(t)),np.array([0,0,np.sin(t)]))      # exp(i t sigma_3)
def add(x,m,s=1): y=list(x); y[m]+=s; return tuple(y)
sites=list(itertools.product(range(S+1),repeat=d))
links=[(x,m) for x in sites for m in range(d) if x[m]<S]
isint=lambda x: all(1<=c<=S-1 for c in x)
interior=[e for e in links if isint(e[0]) or isint(add(e[0],e[1]))]
plaq=[]
for x in sites:
    for m in range(d):
        for n in range(m+1,d):
            if x[m]<S and x[n]<S:
                p=((x,m),(add(x,m),n),(add(x,n),m),(x,n))
                if any(e in interior for e in p): plaq.append(p)
def background(phi):
    U={};B={}
    for (x,m) in links:
        U[(x,m)]=expsig3(phi/2*x[0]) if m==1 else np.array([1.,0,0,0])
        if m==0:   B[(x,m)]=rot(expsig3(-phi/2*(x[0]+1)*x[1]),np.array([1.,0,0]))
        elif m==1: B[(x,m)]=rot(expsig3(phi/2*x[0]),np.array([0,-1.,0]))
        else:      B[(x,m)]=np.zeros(3)
    return U,B
def curlparts(U,p):
    e1,e2,e3,e4=p
    a=U[e1]; ab=qmul(a,U[e2]); abc=qmul(ab,qc(U[e3])); P=qmul(abc,qc(U[e4]))
    one=np.zeros_like(P); one[...,0]=1
    return [(e1,1.,one),(e2,1.,a),(e3,-1.,abc),(e4,-1.,P)],P
def curl(U,B,p):
    parts,P=curlparts(U,p)
    return sum(s*rot(T,B[e]) for e,s,T in parts),P
def kp(k,size):        # a0 with density sqrt(1-a0^2) exp(k a0), Kennedy-Pendleton
    out=np.empty(size); todo=np.arange(size)
    while len(todo):
        kk=k[todo]; r=1-rng.random((4,len(todo)))
        l2=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/(2*kk)
        ok=r[3]**2<=1-l2
        out[todo[ok]]=1-2*l2[ok]; todo=todo[~ok]
    return out
def heatbath(U,b,e,N):
    A=np.zeros((N,4))
    for p in plaq:
        if e not in p: continue
        i=p.index(e); e1,e2,e3,e4=p
        a,bb,c,dd=[np.broadcast_to(U[f],(N,4)) for f in p]
        # Re(a b c^-1 d^-1) written as Re(U_e * W)
        if i==0: W=qmul(qmul(bb,qc(c)),qc(dd))
        elif i==1: W=qmul(qmul(qc(c),qc(dd)),a)
        elif i==2: W=qc(qmul(qmul(qc(dd),a),bb))
        else: W=qc(qmul(qmul(a,bb),qc(c)))
        # for i=2: P=a b c^-1 d^-1, Re P = Re(c^-1 (d^-1 a b)) = Re((d^-1 a b)^-1 c) ; same way for i=3
        A+=W
    k=np.linalg.norm(A,axis=1); V=A/k[:,None]
    a0=kp(b*k,N); v=rng.normal(size=(N,3)); v/=np.linalg.norm(v,axis=1)[:,None]
    X=np.concatenate([a0[:,None],np.sqrt(np.maximum(0,1-a0**2))[:,None]*v],1)
    U[e]=qmul(X,qc(V))
def run(phi,b,N,therm,meas):
    U0,B=background(phi)
    zero=max(np.abs(curl(U0,B,p)[0]).max() for p in plaq)
    U={e:np.broadcast_to(U0[e],(N,4)).copy() for e in links}
    c=(1,)*d; fl=((0,1,1,1),0)
    idx={e:i for i,e in enumerate(interior)}
    G=np.zeros((24,24)); h=np.zeros(24); c0=0.; R=0.; T=0.; n=0; act=0.
    for it in range(therm+meas):
        for e in interior: heatbath(U,b,e,N)
        if it<therm: continue
        # The heat bath moves the free gauge rotation at the centre only slowly at large b. The law is invariant
        # under it, so draw it afresh from Haar measure before each measurement.
        r=rng.normal(size=(N,4)); r/=np.linalg.norm(r,axis=1)[:,None]
        for m in range(d):
            U[(c,m)]=qmul(r,U[(c,m)]); f=(add(c,m,-1),m); U[f]=qmul(U[f],qc(r))
        g=U[fl]                                        # U_f g^-1 = 1
        BR=dict(B)
        for e in interior:
            if e[0]==c: BR[e]=rot(qc(g),B[e])          # tail at the centre: Ad(g^-1) B
        for p in plaq:
            parts,P=curlparts(U,p); act+=(1-P[...,0]).mean()
            dl=sum(s*rot(Tm,BR[e]) for e,s,Tm in parts); R+=(dl**2).sum(-1).mean()
            df=sum(s*rot(Tm,B[e]) for e,s,Tm in parts); T+=(df**2).sum(-1).mean()
            fixed=np.zeros((N,3)); M=np.zeros((N,3,24))
            for e,s,Tm in parts:
                if e in idx:
                    for j in range(3): M[:,:,3*idx[e]+j]+=s*rot(np.broadcast_to(Tm,(N,4)),np.eye(3)[j])
                else: fixed+=s*rot(np.broadcast_to(Tm,(N,4)),B[e])
            G+=np.einsum('nia,nib->ab',M,M)/N; h+=np.einsum('nia,ni->a',M,fixed)/N; c0+=(fixed**2).sum(-1).mean()
        n+=1
    G/=n;h/=n;c0/=n
    best=c0-h@np.linalg.lstsq(G,h,rcond=None)[0]
    return zero,b*best,b*T/n,b*R/n,b*act/n
print('interior links',len(interior),'interior plaquettes',len(plaq))
print('phi   b     curl at classical field   b*E|curl|^2: best fixed ext.   the ext. of row 2432, fixed   rotating ext.   b*E action')
t0=time.time()
for phi in (0.1,0.4):
    for b in (4,16,64,256):
        z,f,t,r,a=run(phi,b,400,60,60)
        print('%.1f %5d   %.1e   %12.2f   %12.2f   %10.3f   %8.3f   (%.0f s)'%(phi,b,z,f,t,r,a,time.time()-t0)); sys.stdout.flush()
