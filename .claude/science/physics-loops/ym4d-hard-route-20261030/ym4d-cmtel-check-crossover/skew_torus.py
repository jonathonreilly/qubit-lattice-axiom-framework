"""Skew-torus test (row 2311), written before reading row 2298's code.
Group Q8 in SU(2). Lattice 3D: spatial n1=2, n2=1; time T in {1,2}.
Exact: Z * 8^{#links} is an integer polynomial in q = exp(-beta).
Compares (A) trace Tr(Omega_z tau_s T^T) built from an explicit transfer
kernel with (B) a geometric cell complex Z^3/Lambda, Lambda=<(2,0,0),(0,1,0),(s,0,T)>,
with the centre sign on the (1,3) plaquette at (x1=0,t=0)."""
import itertools, numpy as np, sys
# Q8 as quaternions
els = []
for sgn in (1,-1):
    for k in range(4):
        v=[0,0,0,0]; v[k]=sgn; els.append(tuple(v))
idx = {e:i for i,e in enumerate(els)}
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
G=8
MUL=np.array([[idx[qmul(a,b)] for b in els] for a in els],dtype=np.int64)
INV=np.array([idx[(a[0],-a[1],-a[2],-a[3])] for a in els],dtype=np.int64)
EXP=np.array([1-a[0] for a in els],dtype=np.int64)   # 1 - Re tr U/2 in {0,1,2}
MINUS=idx[(-1,0,0,0)]; ONE=idx[(1,0,0,0)]
assert all(MUL[i,INV[i]]==ONE for i in range(G))
def plaq(a,b,c,d):  # a b c^-1 d^-1 (arrays)
    return MUL[MUL[MUL[a,b],INV[c]],INV[d]]
# ---- (A) transfer kernel. spatial state: (U1(0),U1(1),U2(0),U2(1)) -> index
NS=G**4
st=np.array(list(itertools.product(range(G),repeat=4)),dtype=np.int64)  # NS x 4
def sidx(a):  # a: (...,4)
    return ((a[...,0]*G+a[...,1])*G+a[...,2])*G+a[...,3]
def kernel_poly():
    """K[u,u',m] = #{V in G^2 : exponent m}, plaquettes: spatial (1,2) on slice u,
    temporal (1,3),(2,3) between u and u'. Returns uint8 (NS,NS,13)."""
    K=np.zeros((NS,NS,13),dtype=np.uint8)
    u=st
    # spatial plaquettes on slice u: (1,2) at x: U1(x) U2(x+1) U1(x+e2)^-1 U2(x)^-1, x+e2=x
    msp=np.zeros(NS,dtype=np.int64)
    for x in (0,1):
        msp+=EXP[plaq(u[:,x],u[:,2+(x+1)%2],u[:,x],u[:,2+x])]
    for V0 in range(G):
        for V1 in range(G):
            V=(V0,V1)
            m=np.zeros((NS,NS),dtype=np.int64)+msp[:,None]
            for x in (0,1):
                # (1,3) at x: U1(x,t) V(x+1) U1'(x)^-1 V(x)^-1
                m+=EXP[plaq(u[:,x][:,None],np.full((1,1),V[(x+1)%2]),u[:,x][None,:],np.full((1,1),V[x]))]
                # (2,3) at x: U2(x,t) V(x) U2'(x)^-1 V(x)^-1
                m+=EXP[plaq(u[:,2+x][:,None],np.full((1,1),V[x]),u[:,2+x][None,:],np.full((1,1),V[x]))]
            for e in range(13):
                K[:,:,e]+=(m==e).astype(np.uint8)
    return K
def phi(s,z):
    """phi(U)_i(x) = z^{[i=1,x1=0]} U_i(x+s). returns index map NS->NS"""
    u=st.copy()
    out=np.empty_like(u)
    for x in (0,1):
        out[:,x]=u[:,(x+s)%2]; out[:,2+x]=u[:,2+(x+s)%2]
    if z==-1: out[:,0]=MUL[MINUS,out[:,0]]
    return sidx(out)
def trace_T1(K,s,z):
    p=phi(s,z); b=np.arange(NS)
    return K[p,b,:].astype(np.int64).sum(axis=0)   # sum_b K(phi(b),b)
def trace_T2(K,s,z):
    p=phi(s,z)
    res=np.zeros(25,dtype=np.int64)
    # sum_{a,b} K[phi(b),a,i] K[a,b,j]
    for b0 in range(0,NS,256):
        bs=np.arange(b0,min(NS,b0+256))
        A=K[p[bs],:,:].astype(np.int64)          # (nb, NS, 13): index [b,a,i]
        B=K[:,bs,:].astype(np.int64).transpose(1,0,2)  # [b,a,j]
        res+=np.einsum('bai,baj->ij',A,B).ravel()[:0].sum() if False else 0
        M=np.einsum('bai,baj->ij',A,B)
        for i in range(13):
            for j in range(13): res[i+j]+=M[i,j]
    return res
# ---- (B) geometric complex
def geom(s,z,T,carry_bug=None,departure=False):
    """links: (x1,t,dir) dir in {1,2,3}; x2 = 0. reduce via Lambda."""
    sh = 0 if departure else s
    def red(x1,t):
        k=t//T; return ((x1-k*sh)%2, t-k*T)
    links={}
    for x1 in (0,1):
        for t in range(T):
            for d in (1,2,3): links[(x1,t,d)]=len(links)
    NL=len(links)
    def L(x1,t,d,bug=False):
        if bug:  # departure-site carry for this one link
            k=t//T; return links[(x1%2,t-k*T,d)]
        a,b=red(x1,t); return links[(a,b,d)]
    plaqs=[]  # (l1,l2,l3,l4,sign)
    step={1:(1,0),2:(0,0),3:(0,1)}
    for x1 in (0,1):
        for t in range(T):
            for (mu,nu) in ((1,2),(1,3),(2,3)):
                dm=step[mu]; dn=step[nu]
                bug = carry_bug is not None and carry_bug==(x1,t,mu,nu)
                l1=L(x1,t,mu); l2=L(x1+dm[0],t+dm[1],nu)
                l3=L(x1+dn[0],t+dn[1],mu,bug=bug); l4=L(x1,t,nu)
                sg = (z==-1 and (mu,nu)==(1,3) and x1==0 and t==0)
                plaqs.append((l1,l2,l3,l4,sg))
    # brute force with tree gauge: none for T=1 (6 links); for T=2 fix links
    return NL,plaqs
def brute(NL,plaqs,fix=()):
    free=[l for l in range(NL) if l not in fix]
    nfree=len(free)
    hist=np.zeros(2*len(plaqs)+1,dtype=np.int64)
    inner=min(nfree,6); outer=nfree-inner
    innerc=np.array(list(itertools.product(range(G),repeat=inner)),dtype=np.int64)
    for oc in itertools.product(range(G),repeat=outer):
        cfg=np.empty((len(innerc),NL),dtype=np.int64)
        for l in fix: cfg[:,l]=ONE
        for k,l in enumerate(free[:outer]): cfg[:,l]=oc[k]
        for k,l in enumerate(free[outer:]): cfg[:,l]=innerc[:,k]
        m=np.zeros(len(innerc),dtype=np.int64)
        for (a,b,c,d,sg) in plaqs:
            P=plaq(cfg[:,a],cfg[:,b],cfg[:,c],cfg[:,d])
            if sg: P=MUL[MINUS,P]
            m+=EXP[P]
        hist+=np.bincount(m,minlength=len(hist))
    return hist, G**len(fix)
def fmt(h): 
    h=np.trim_zeros(np.asarray(h),'b'); return list(map(int,h))
if __name__=='__main__':
    print("building kernel...",flush=True)
    K=kernel_poly()
    out={}
    for T in (1,2):
        for s in (0,1):
            for z in (1,-1):
                tr = trace_T1(K,s,z) if T==1 else trace_T2(K,s,z)
                NL,pl=geom(s,z,T)
                if T==1: g,mult=brute(NL,pl)
                else:
                    # tree gauge: temporal links at t=0 (sites (x1,1) interior) -> identity
                    g,mult=brute(NL,pl,fix=(2,8,0))  # tree: (0,0,3),(1,0,3),(0,0,1)
                g=g*mult
                ok = fmt(tr)==fmt(g)
                print(f"T={T} s={s} z={z:+d} trace={fmt(tr)} geom={fmt(g)} equal={ok} beta0: trace_total={int(tr.sum())} 8^links={G**(NL)}",flush=True)
                out[(T,s,z)]=fmt(g)
    for T in (1,2):
        for z in (1,-1):
            print(f"T={T} z={z:+d} translated==untranslated? {out[(T,1,z)]==out[(T,0,z)]}")
    # departure variant and single inconsistent carry, T=1, s=1
    for z in (1,-1):
        NL,pl=geom(1,z,1,departure=True); g,_=brute(NL,pl)
        print(f"departure-site (all seam links) s=1 z={z:+d}: {fmt(g)} equals arrival? {fmt(g)==out[(1,1,z)]}")
        NL,pl=geom(1,z,1,carry_bug=(0,0,1,3)); g,_=brute(NL,pl)
        print(f"one inconsistent carry (plaquette (1,3) at x1=0) s=1 z={z:+d}: {fmt(g)} equals arrival? {fmt(g)==out[(1,1,z)]}")
