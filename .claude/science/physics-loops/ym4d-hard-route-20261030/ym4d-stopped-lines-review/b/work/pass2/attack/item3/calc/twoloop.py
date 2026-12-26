# Two-loop (order 1/b) coefficient of the one-wall curvature H_b(s) of the SU(2) Wilson slab of row 2312.
#   -log Z = b S0(alpha) + (1/2) log det A(alpha) + W2(alpha)/b + O(b^-2),   H_b(s) = b + F(s) + F2(s)/b + ...
# so I_s(b) = dH/db - 1 = -F2(s)/b^2 + O(b^-3).   Frame: temporal links gauged away from the top wall (row 2312, line 60).
# Bottom links w_x w_{x+i}^{-1}; top links exp(alpha T/s) in direction 1; interior links exp(xi) exp(t alpha T/s^2).
import numpy as np, itertools, math, subprocess, sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
def L(q):
    a,b,c,d=q
    return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]],float)
e=[L((0,1,0,0)),L((0,0,1,0)),L((0,0,0,1))]
E={0:np.eye(4)}
for n in range(1,5):
    arr=np.zeros((3,)*n+(4,4))
    for idx in itertools.product(range(3),repeat=n):
        M=np.zeros((4,4))
        for pm in itertools.permutations(idx):
            m=np.eye(4)
            for a in pm: m=m@e[a]
            M+=m
        arr[idx]=M/math.factorial(n)
    E[n]=arr
def expT(a): return L((math.cos(a),0,0,math.sin(a)))       # exp(a T), T = e_3
def plaquettes(s,a,n):
    """types at spatial site 0; each slot = (slot id, offset, eps, constant matrix that follows it)"""
    I=np.eye(4); u=np.eye(3,dtype=int); o=np.zeros(3,int); W=3*(s-1); out=[]
    lk=lambda t,i:3*(t-1)+i
    for i in range(3):
        C=expT(-a) if i==0 else I
        out.append([(W,o,1,I),(W,u[i],-1,C),(lk(1,i),o,-1,I)])            # t = 0
        for t in range(1,s-1): out.append([(lk(t,i),o,1,C),(lk(t+1,i),o,-1,I)])
        out.append([(lk(s-1,i),o,1,C)])                                     # t = s-1
    for t in range(1,s):
        for i,j in ((0,1),(0,2),(1,2)):
            Bi=expT(t*a) if i==0 else I; Bim=expT(-t*a) if i==0 else I
            out.append([(lk(t,i),o,1,Bi),(lk(t,j),u[i],1,Bim),(lk(t,i),u[j],-1,I),(lk(t,j),o,-1,I)])
    return out
def Dn(slots,n):
    m=len(slots); arr=np.zeros((12,)*n)
    for ks in itertools.combinations_with_replacement(range(m),n):
        cur=np.eye(4)[None]                        # flattened index first
        for k in range(m):
            c=ks.count(k); sid,off,eps,C=slots[k]
            B=(eps**c)*E[c].reshape(-1,4,4)@C
            cur=np.einsum('xab,ybc->xyac',cur,B).reshape(-1,4,4)
        T=-cur[:,0,0].reshape((3,)*n)
        for perm in set(itertools.permutations(range(n))):
            kk=[ks[p] for p in perm]
            arr[tuple(slice(3*k,3*k+3) for k in kk)]=np.transpose(T,perm)
    return arr
def W2(s,alpha,n=None,verbose=False,parts=False):
    n=n or s; a=alpha/s**2; V=n**3; ns=3*(s-1)+1; nv=3*ns; W=3*(s-1)
    P=plaquettes(s,a,n); D2=[Dn(p,2) for p in P]; D3=[Dn(p,3) for p in P]; D4=[Dn(p,4) for p in P]
    A=np.zeros((n,n,n,nv,nv)); g1=np.zeros(nv)
    for p,d2 in zip(P,D2):
        d1=Dn(p,1)
        for k,(sk,ok,_,_) in enumerate(p):
            g1[3*sk:3*sk+3]+=d1[3*k:3*k+3]
            for l,(sl,ol,_,_) in enumerate(p):
                r=(ol-ok)%n
                A[r[0],r[1],r[2],3*sk:3*sk+3,3*sl:3*sl+3]+=d2[3*k:3*k+3,3*l:3*l+3]
    assert abs(g1).max()<1e-13, abs(g1).max()
    Ah=np.fft.rfftn(A,axes=(0,1,2)); del A
    kz=Ah.shape[2]; wt=np.array([1 if (k==0 or 2*k==n) else 2 for k in range(kz)])
    ld=0.0
    G0=np.zeros((nv,nv)); G0[:3*W,:3*W]=np.linalg.inv(Ah[0,0,0,:3*W,:3*W].real)
    ld+=np.linalg.slogdet(Ah[0,0,0,:3*W,:3*W].real)[1]
    assert abs(Ah[0,0,0,3*W:]).max()<1e-12
    Ah[0,0,0]=np.eye(nv)
    for x in range(n):
        for y in range(n):
            ld+=(wt*np.linalg.slogdet(Ah[x,y])[1]).sum()
            Ah[x,y]=np.linalg.inv(Ah[x,y])
    Ah[0,0,0]=G0
    G=np.fft.irfftn(Ah,s=(n,n,n),axes=(0,1,2)); del Ah
    quart=0.0; t=np.zeros(nv)
    for p,d3,d4 in zip(P,D3,D4):
        m=len(p); g=np.zeros((12,12))
        for k,(sk,ok,_,_) in enumerate(p):
            for l,(sl,ol,_,_) in enumerate(p):
                r=(ol-ok)%n; g[3*k:3*k+3,3*l:3*l+3]=G[r[0],r[1],r[2],3*sk:3*sk+3,3*sl:3*sl+3]
        quart+=np.einsum('ijkl,ij,kl',d4,g,g,optimize=True)
        tl=np.einsum('kij,ij->k',d3,g)
        for k,(sk,ok,_,_) in enumerate(p): t[3*sk:3*sk+3]+=tl[3*k:3*k+3]
    fn=os.path.join(HERE,'tmp_s%d.bin'%s)
    with open(fn,'wb') as f:
        np.array([n,nv,len(P),0],np.int32).tofile(f)
        np.array([len(p) for p in P],np.int32).tofile(f)
        sl=np.zeros((len(P),4),np.int32); of=np.zeros((len(P),4,3),np.int32)
        for q,p in enumerate(P):
            for k,(sk,ok,_,_) in enumerate(p): sl[q,k]=sk; of[q,k]=ok
        sl.tofile(f); of.tofile(f); np.array(D3).tofile(f); G.tofile(f)
    sun=float(subprocess.run([os.path.join(HERE,'sunset'),fn],capture_output=True,text=True,check=True).stdout)
    os.remove(fn)
    dumb=t@G0@t; tr=np.trace(G[0,0,0]); trw=np.trace(G[0,0,0,3*W:,3*W:])
    w2=V*(quart/8-sun/12-dumb/8+tr/3)+2*trw/3
    if parts: return w2,0.5*ld,dict(quart=V*quart/8,sun=-V*sun/12,dumb=-V*dumb/8,haar=V*tr/3,fp=2*trw/3)
    return w2,0.5*ld
if __name__=='__main__':
    h=float(sys.argv[1])
    for s in map(int,sys.argv[2:]):
        t0=time.time()
        w0,l0,parts=W2(s,0.0,parts=True); w1,l1=W2(s,h); w2,l2=W2(s,2*h)
        a1,a2=2*(w1-w0)/h**2,2*(w2-w0)/(2*h)**2; F2=(4*a1-a2)/3
        b1,b2=2*(l1-l0)/h**2,2*(l2-l0)/(2*h)**2; F1=(4*b1-b2)/3
        print('s=%d  F(s)=%.9f  F2(s)=%.9f  -F2=%.6f  W2(0)/s^4=%.8f  [raw %.6f %.6f] parts %s  %.1fs'%(s,F1,F2,-F2,w0/s**4,a1,a2,{k:round(v/s**4,6) for k,v in parts.items()},time.time()-t0),flush=True)
