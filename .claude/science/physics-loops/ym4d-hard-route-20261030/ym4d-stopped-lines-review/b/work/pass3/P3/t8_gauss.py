# Own check of F(s) in test T8: one-loop term of the wall stiffness H_b(s) = -d^2/d alpha^2 log Z on the slab s^3 x s with flat walls.
# F = (1/2) d^2/d alpha^2 log det Hess(alpha) at alpha = 0; background U_1(t) = exp(sigma_3-type * alpha t/s^2); tree gauge: temporal links of the first layers fixed.
import numpy as np, sys, itertools
def q(a,b,c,d): return np.array([a,b,c,d],float)
def mul(x,y):
    a0,a1,a2,a3=x; b0,b1,b2,b3=y
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2+a2*b0+a3*b1-a1*b3, a0*b3+a3*b0+a1*b2-a2*b1])
def inv(x): return np.array([x[0],-x[1],-x[2],-x[3]])
T=[q(0,1,0,0),q(0,0,1,0),q(0,0,0,1)]
def build(s,al):
    sites=list(itertools.product(range(s),repeat=3)); sid={x:i for i,x in enumerate(sites)}
    def U(t,x,m):
        if m==1: th=al*t/s**2; return q(np.cos(th),0,0,np.sin(th))
        return q(1,0,0,0)
    # free links: spatial at t=1..s-1, temporal at layers t>=1 (layers t=0..s-2 to the interior vertices t=1..s-1 are the tree)
    idx={}
    for t in range(1,s):
        for x in sites:
            for m in (1,2,3): idx[(t,x,m)]=len(idx)
    for x in sites: idx[(s-1,x,0)]=len(idx)     # only the last temporal layer stays free
    n=3*len(idx); H=np.zeros((n,n))
    def up(t,x,m):
        if m==0: return t+1,x
        y=list(x); y[m-1]=(y[m-1]+1)%s; return t,tuple(y)
    def plaq(t,x,m,k):
        a=up(t,x,m); b=up(t,x,k)
        return [((t,x,m),1),((a[0],a[1],k),1),((b[0],b[1],m),-1),((t,x,k),-1)]
    for t in range(0,s+1):
        for x in sites:
            for m in range(4):
                for k in range(m+1,4):
                    if m==0 and t==s: continue
                    if m>0 and (t==0 or t==s): continue
                    L=plaq(t,x,m,k)
                    # link variable: exp(xi) U ; for inverse: U^-1 exp(-xi)
                    fac=[]; ins=[]
                    for (l,o) in L:
                        u=U(*l)
                        fac.append(u if o==1 else inv(u))
                    pre=[q(1,0,0,0)]
                    # sequence of slots: for o=+1 insertion before factor, for o=-1 after factor
                    seq=[]
                    for j,(l,o) in enumerate(L):
                        if o==1: seq.append(('I',l,1.0)); seq.append(('U',fac[j]))
                        else: seq.append(('U',fac[j])); seq.append(('I',l,-1.0))
                    # cumulative products
                    slots=[j for j,z in enumerate(seq) if z[0]=='I' and z[1] in idx]
                    def prod(a,b):
                        r=q(1,0,0,0)
                        for z in seq[a:b]:
                            if z[0]=='U': r=mul(r,z[1])
                        return r
                    full=prod(0,len(seq))
                    for ia,ja in enumerate(slots):
                        A=prod(0,ja); la=idx[seq[ja][1]]; sa=seq[ja][2]
                        # diagonal: exp(xi)= 1+xi+xi^2/2, xi^2=-|xi|^2 : second derivative of Re = -Re full
                        for c in range(3): H[3*la+c,3*la+c]+=full[0]   # S=1-Re
                        for jb in slots[ia+1:]:
                            B=prod(ja,jb); C=prod(jb,len(seq)); lb=idx[seq[jb][1]]; sb=seq[jb][2]
                            for c in range(3):
                                X=mul(mul(A,T[c]),B)
                                for d in range(3):
                                    v=-sa*sb*mul(mul(X,T[d]),C)[0]
                                    H[3*la+c,3*lb+d]+=v; H[3*lb+d,3*la+c]+=v
    return H
def F(s,h=0.02):
    ld=[]
    for al in (-h,0,h):
        w=np.linalg.slogdet(build(s,al)); assert w[0]>0; ld.append(w[1])
    return 0.5*(ld[0]+ld[2]-2*ld[1])/h**2
for s in (2,3,4):
    print("s=%d  F = %.6f (h=0.02)  %.6f (h=0.04)"%(s,F(s,0.02),F(s,0.04)),flush=True)
print("review/raw output: -0.219940, -0.509649, -0.791455")
